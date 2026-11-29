import unittest

from adapters import adapt_student_profile, adapt_p4_program
from engine import recommend, recommend_grouped
from scoring import calculate_score


class TestRegressions(unittest.TestCase):
    def test_catalogue_candidates_are_conditional_and_known_constraints_remain_strict(self):
        student = {
            "bac_type": "sciences_mathematiques_a", "preferred_city": "Casablanca",
            "can_relocate": True, "other_cities_text": "Rabat",
            "interests": ["informatique"], "preferred_type": "prive",
            "max_annual_budget": 50000, "grades": {"examen_national": 15, "examen_regional": 15},
        }
        route = {"id": "p", "name": "Computer Science", "type": "prive",
                 "direct_post_bac": True, "city": "Casablanca", "interests": ["informatique"],
                 "accepted_bac_types": None, "annual_cost": None}
        def results(program):
            return recommend(student, [program], verified_only=True, include_unverified=True)
        self.assertEqual(results(route)[0]["constraints"]["eligibility"], "unknown")
        self.assertTrue(any("tuition is unknown" in x for x in results(route)[0]["explanations"]))
        for change in [
            {"annual_cost": 51000}, {"annual_tuition_range": [40000, 51000]},
            {"type": "public"}, {"city": "Fès"}, {"interests": ["sante"]},
            {"accepted_bac_types": ["lettres"]}, {"direct_post_bac": False},
            {"preselection_minimum": 16},
        ]:
            self.assertEqual(results(dict(route, **change)), [])
        student["max_annual_budget"] = 0
        self.assertEqual(results(route), [])

    def test_reference_threshold_depends_on_bac_stream(self):
        from engine import matches_verified_requirements
        student = {
            "bac_type": "sciences_mathematiques_a", "interests": ["ingenierie"],
            "preferred_city": "Beni-Mellal", "can_relocate": False,
            "preferred_type": "public", "max_annual_budget": 0,
            "grades": {"examen_national": 13, "examen_regional": 13},
        }
        route = {
            "direct_post_bac": True, "application_requirements_verified": True,
            "accepted_bac_types": ["sciences_mathematiques_a", "sciences_physiques"],
            "interests": ["ingenierie"], "type": "public", "city": "Béni Mellal",
            "annual_cost": 0, "preselection_minimum_by_bac": {
                "sciences_mathematiques_a": 12, "sciences_physiques": 14,
            },
        }
        self.assertTrue(matches_verified_requirements(student, route))
        student["bac_type"] = "sciences_physiques"
        self.assertFalse(matches_verified_requirements(student, route))

    def test_health_interest_with_different_goal_and_selected_cities(self):
        from engine import matches_verified_requirements
        student = {
            "bac_type": "sciences_mathematiques_a", "preferred_city": "Marrakech",
            "can_relocate": True, "other_cities_text": "Casablanca, Rabat",
            "interests": ["sante"], "career_goal": "analyste_donnees",
            "preferred_type": "public", "max_annual_budget": 0,
            "grades": {"examen_national": 16.08, "examen_regional": 16.6},
        }
        route = {
            "id": "med", "name": "Doctor of Medicine", "type": "public",
            "city": "Rabat", "direct_post_bac": True,
            "application_requirements_verified": True,
            "accepted_bac_types": ["sciences_mathematiques_a"],
            "interests": ["sante"], "career_paths": ["professionnel_sante"],
            "annual_cost": 0, "preselection_minimum": 12,
            "admission_formula": "national75_regional25",
        }
        result = recommend(student, [route], verified_only=True)[0]
        self.assertEqual(result["constraints"]["eligibility"], "unknown")
        self.assertTrue(any("16.21/20" in line for line in result["explanations"]))
        self.assertTrue(any("not your declared career goal" in line for line in result["explanations"]))
        self.assertFalse(matches_verified_requirements(student, dict(route, city="Fès")))
        self.assertFalse(matches_verified_requirements(student, dict(route, type="prive")))
        student["grades"]["examen_national"] = 8
        self.assertFalse(matches_verified_requirements(student, route))

    def test_public_application_pathway_mobility_and_budget(self):
        from engine import matches_verified_requirements
        student = {
            "bac_type": "sciences_mathematiques_b", "preferred_city": "marrakech",
            "can_relocate": None, "interests": ["data_ia"], "career_goal": "analyste_donnees",
            "max_annual_budget": 20000, "grades": {"examen_national": 16.4, "examen_regional": 14.43},
        }
        route = {
            "id": "route", "name": "Computing pathway", "type": "public", "city": "Rabat",
            "direct_post_bac": True, "application_requirements_verified": True,
            "accepted_bac_types": ["sciences_mathematiques_b"], "interests": ["informatique"],
            "career_paths": ["analyste_donnees"], "annual_cost": 0,
            "admission_formula": "national75_regional25",
        }
        self.assertTrue(matches_verified_requirements(student, route))
        self.assertEqual(recommend(student, [route], verified_only=True)[0]["constraints"]["eligibility"], "unknown")
        student["can_relocate"] = False
        self.assertFalse(matches_verified_requirements(student, route))
        self.assertTrue(matches_verified_requirements(student, dict(route, city="Marrakech")))
        self.assertFalse(matches_verified_requirements(student, dict(route, city="Marrakech", type="prive", annual_cost=21000)))
        self.assertFalse(matches_verified_requirements(student, dict(route, city="Marrakech", interests=["droit"])))

    def test_private_preference_alone_does_not_dominate(self):
        student = {
            "interests": ["informatique"],
            "skills": ["programmation"],
            "preferred_type": "prive",
        }
        programs = [
            {"name": "Orthophonie fictive", "type": "prive"},
            {
                "name": "Informatique fictive",
                "type": "public",
                "interests": ["informatique"],
                "skills": ["programmation"],
            },
        ]

        results = recommend(student, programs)

        self.assertEqual(results[0]["program"], "Informatique fictive")
        self.assertEqual(results[0]["score"], 50.0)
        self.assertEqual(results[1]["score"], 10.0)

    def test_missing_data_does_not_invent_a_score(self):
        self.assertIsNone(calculate_score({}, {}))

    def test_bac_code_and_zero_values_are_preserved(self):
        student = adapt_student_profile({
            "bac": "Sciences mathématiques A",
            "code_bac": "sciences_mathematiques_a",
            "notes": {"mathematiques": 0.0},
            "budget_annuel_max": 0.0,
        })

        self.assertEqual(student["bac_type"], "sciences_mathematiques_a")
        self.assertEqual(student["bac_text"], "Sciences mathématiques A")
        self.assertEqual(student["grades"]["mathematiques"], 0.0)
        self.assertEqual(student["max_annual_budget"], 0.0)

    def test_ambiguous_bac_remains_unknown(self):
        student = adapt_student_profile({
            "bac": "Sciences mathématiques",
        })

        self.assertIsNone(student["bac_type"])

    def test_uncertain_city_is_kept_with_warning(self):
        program = adapt_p4_program(
            {
                "program_id": "test-program",
                "interests": ["informatique"],
                "institution_id": "test-institution",
                "name": "Formation fictive",
            },
            {
                "institution_id": "test-institution",
                "city": "Rabat",
                "city_status": "source",
                "entity_type": "etablissement",
                "sector": "public",
            },
        )

        results = recommend(
            {"preferred_city": "Rabat", "can_relocate": False, "interests": ["informatique"]},
            [program],
        )

        self.assertIsNone(program["city"])
        self.assertEqual(len(results), 1)
        self.assertIn(
            "Localisation à vérifier.",
            results[0]["constraints"]["reasons"],
        )

    def test_known_other_city_is_excluded(self):
        results = recommend(
            {"preferred_city": "Rabat", "can_relocate": False},
            [{"name": "Formation fictive", "city": "Marrakech"}],
        )

        self.assertEqual(results, [])

    def test_grouped_results_respect_location_and_budget(self):
        student = {
            "preferred_city": "Rabat",
            "can_relocate": False,
            "max_annual_budget": 0,
        }
        programs = [
            {"name": "Rabat", "city": "Rabat", "annual_cost": 0},
            {"name": "Autre ville", "city": "Marrakech", "annual_cost": 0},
            {"name": "Campus inconnu", "city": None, "annual_cost": None},
            {"name": "Hors budget", "city": None, "annual_cost": 1000},
        ]

        student["interests"] = ["informatique"]
        for program in programs:
            program["interests"] = ["informatique"]

        results = recommend_grouped(student, programs)

        self.assertEqual(
            [item["program"] for item in results["recommendations"]],
            ["Rabat"],
        )
        self.assertEqual(
            [item["program"] for item in results["location_to_verify"]],
            ["Campus inconnu"],
        )

if __name__ == "__main__":
    unittest.main()

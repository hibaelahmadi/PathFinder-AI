# PathFinder AI - Recommendation Engine

if __package__:
    from .constraints import check_constraints, normalize_city
    from .ranking import rank_programs, recommendation_sort_key
else:
    from constraints import check_constraints, normalize_city
    from ranking import rank_programs, recommendation_sort_key


def matches_verified_requirements(student, program, *, include_unverified=False):
    """Only return programs with documented, testable admission conditions."""
    if not program.get("direct_post_bac") or not (include_unverified or
        program.get("admissions_current_verified") or program.get("published_access_verified")
        or program.get("application_requirements_verified")
    ):
        return False
    accepted = program.get("accepted_bac_types")
    if (accepted is None and not include_unverified) or (accepted is not None and student.get("bac_type") not in accepted):
        return False
    interests = set(student.get("interests") or [])
    program_interests = set(program.get("interests") or [])
    computing = {"informatique", "data_ia"}
    related_computing = bool(interests & computing and program_interests & computing)
    goal_match = bool(student.get("career_goal") and student["career_goal"] in (program.get("career_paths") or []))
    if not interests & program_interests and not related_computing and not (include_unverified and not interests and goal_match):
        return False
    # Career goals contribute to the compatibility score, but must not
    # veto a documented interest when the student is exploring options.
    preferred_type = student.get("preferred_type")
    sector = program.get("type")
    if preferred_type and preferred_type != sector:
        return False
    if sector != "public" or program.get("annual_cost") is not None:
        cost = program.get("annual_cost")
        budget = student.get("max_annual_budget")
        tuition_range = program.get("annual_tuition_range")
        if cost is None and tuition_range:
            cost = max(tuition_range)
        if cost is None and (not include_unverified or (sector != "public" and (budget is None or budget <= 0))):
            return False
        if cost is not None and cost > 0 and (budget is None or cost > budget):
            return False
    # A verified but undocumented threshold cannot be inferred from a score.
    minimum_grades = program.get("admission_minimum_grades")
    if program.get("admission_minimum_grades_by_bac"):
        minimum_grades = program["admission_minimum_grades_by_bac"].get(student.get("bac_type"))
    if minimum_grades is None and (program.get("application_requirements_verified") or include_unverified):
        minimum_grades = {}
    if not isinstance(minimum_grades, dict):
        return False
    if any(isinstance(minimum, bool) or not isinstance(minimum, (int, float))
           or not 0 <= minimum <= 20 for minimum in minimum_grades.values()):
        return False
    grades = student.get("grades") or {}
    if any((grades.get(subject) is None and not include_unverified) or (grades.get(subject) is not None and grades[subject] < minimum)
           for subject, minimum in minimum_grades.items()):
        return False
    cutoff = preselection_cutoff(student, program)
    if cutoff is not None:
        score = preselection_score(student)
        if (score is None and not include_unverified) or (score is not None and score < cutoff):
            return False
    if student.get("can_relocate") is False and normalize_city(student.get("preferred_city")) != normalize_city(program.get("city")):
        return False
    other_cities = student.get("other_cities_text")
    if student.get("can_relocate") is True and other_cities:
        choices = other_cities.split(",") if isinstance(other_cities, str) else other_cities
        allowed = {normalize_city(city) for city in choices if city}
        allowed.add(normalize_city(student.get("preferred_city")))
        if normalize_city(program.get("city")) not in allowed:
            return False
    return bool(program.get("city"))


def preselection_score(student):
    grades = student.get("grades") or {}
    national, regional = grades.get("examen_national"), grades.get("examen_regional")
    if national is not None and regional is not None:
        return national * .75 + regional * .25
    return None


def preselection_cutoff(student, program):
    return (program.get("preselection_minimum_by_bac") or {}).get(
        student.get("bac_type"), program.get("preselection_minimum")
    )


def recommend(student, programs, top_n=5, *, verified_only=False, include_unverified=False):
    """
    Filtre les formations incompatibles, puis classe
    les formations restantes.

    Les contraintes inconnues sont signalées dans
    le résultat, sans exclure la formation.
    """
    if isinstance(top_n, bool) or not isinstance(top_n, int):
        raise TypeError("top_n doit être un entier.")

    if top_n < 1:
        raise ValueError("top_n doit être supérieur ou égal à 1.")

    recommendations = []

    for program in programs:
        provisional_location = bool(verified_only and include_unverified and not program.get("city") and program.get("reported_city"))
        if provisional_location:
            program = dict(program, city=program["reported_city"])
        if verified_only and not matches_verified_requirements(student, program, include_unverified=include_unverified):
            continue
        constraints = check_constraints(student, program)

        if constraints["eligibility"] == "ineligible":
            continue

        if constraints["feasibility"] == "not_feasible":
            continue

        # Réutilise le calcul du score et des explications.
        recommendation = rank_programs(
            student,
            [program],
            top_n=1
        )[0]

        if recommendation["score"] is None or recommendation["score"] <= 0:
            continue

        recommendation["constraints"] = constraints
        if verified_only and include_unverified:
            missing = []
            if provisional_location:
                missing.append("Reported campus: " + program["city"] + ". Confirm the exact study location.")
                constraints["feasibility"] = "unknown"
            if not (program.get("published_access_verified") or program.get("admissions_current_verified") or program.get("application_requirements_verified")):
                missing.append("Current admission requirements and programme availability are not verified.")
            if not program.get("accepted_bac_types"):
                missing.append("Accepted Baccalaureate streams must be confirmed.")
            if program.get("annual_cost") is None:
                if program.get("annual_tuition_range"):
                    missing.append("Published tuition range: " + "–".join(map(str, program["annual_tuition_range"])) + " MAD/year; confirm the current fees.")
                else:
                    missing.append("Annual tuition is unknown; affordability cannot be confirmed.")
            if preselection_cutoff(student, program) is not None and preselection_score(student) is None:
                missing.append("National and regional grades are required to check the preselection threshold.")
            minima = program.get("admission_minimum_grades_by_bac", {}).get(student.get("bac_type")) if program.get("admission_minimum_grades_by_bac") else program.get("admission_minimum_grades")
            if minima and any((student.get("grades") or {}).get(subject) is None for subject in minima):
                missing.append("Some required grades are missing.")
            if minima is None and not program.get("application_requirements_verified"):
                missing.append("No verified numerical admission criteria are available.")
            if missing:
                constraints["eligibility"] = "unknown"
                constraints["reasons"].extend(missing)
                recommendation["explanations"].extend(missing)
        if verified_only and program.get("application_requirements_verified"):
            constraints["eligibility"] = "unknown"
            constraints["reasons"].append("Current selection requirements must be confirmed.")
            recommendation["explanations"].append(
                "Application pathway only: confirm current entry rules, selection and admission. Admission is not guaranteed."
            )
            if program.get("admission_formula") == "national75_regional25":
                score = preselection_score(student)
                if score is not None:
                    cutoff = preselection_cutoff(student, program)
                    detail = (f"The score meets the {program.get('academic_year')} reference preselection threshold of {cutoff}/20; verify the current campaign."
                              if cutoff is not None else "The selection cutoff must be confirmed.")
                    recommendation["explanations"].append(
                        f"Preselection score: {score:.2f}/20. {detail} The competition and catchment rules must be confirmed."
                    )
        if verified_only and student.get("career_goal") and program.get("career_paths") and student["career_goal"] not in program["career_paths"]:
            recommendation["explanations"].append("This programme matches your interests but not your declared career goal.")
        if verified_only and student.get("can_relocate") is None and normalize_city(student.get("preferred_city")) != normalize_city(program.get("city")):
            recommendation["explanations"].append("Outside your preferred city: relocation must be confirmed.")
        if verified_only and program.get("published_access_verified"):
            recommendation["explanations"].append(
                "Your baccalaureate meets the published entry criteria. Confirm the registration area and the annual admission notice."
            )
        recommendations.append(recommendation)

    recommendations.sort(
        key=lambda item: (
            item["constraints"]["eligibility"] == "eligible",
            item["constraints"]["feasibility"] == "feasible",
            recommendation_sort_key(item),
        ) if verified_only else recommendation_sort_key(item),
        reverse=True,
    )

    return recommendations[:top_n]
def recommend_grouped(student, programs, top_n=5):
    """Sépare les résultats lorsque la mobilité est refusée."""
    if isinstance(top_n, bool) or not isinstance(top_n, int):
        raise TypeError("top_n doit être un entier.")

    if top_n < 1:
        raise ValueError("top_n doit être supérieur ou égal à 1.")

    programs = list(programs)
    preferred_city = student.get("preferred_city")

    # Sans contrainte géographique stricte, garder le classement habituel.
    if student.get("can_relocate") is not False or not preferred_city:
        return {
            "recommendations": recommend(student, programs, top_n),
            "location_to_verify": [],
        }

    known_location = []
    unknown_location = []

    for program in programs:
        if program.get("city"):
            known_location.append(program)
        else:
            unknown_location.append(program)

    # recommend() exclut toujours les villes incompatibles,
    # les bacs incompatibles et les coûts dépassant le budget.
    return {
        "recommendations": recommend(
            student, known_location, top_n
        ),
        "location_to_verify": recommend(
            student, unknown_location, top_n
        ),
    }

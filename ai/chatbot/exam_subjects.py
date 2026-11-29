"""School candidates, MEN circular 014X26 (2026), annexes 1 and 2."""

REGIONAL = ("first_foreign_language", "arabe", "islamic_education", "histoire_geographie")
SCIENCE = ("mathematiques", "physique_chimie")
COMMON = ("philosophie", "second_foreign_language")
ECONOMICS = ("mathematiques", "economics_statistics", "financial_accounting", "business_organisation")
LITERATURE = ("arabe", "histoire_geographie")
ORIGINAL = ("tafsir_hadith", "arabic_literature", "arabic_linguistics", "philosophie", "second_foreign_language")
TECH = REGIONAL[:3]

PAPERS = {
    "sciences_mathematiques_a": (REGIONAL, SCIENCE + ("sciences_vie_terre",) + COMMON),
    "sciences_mathematiques_b": (REGIONAL, SCIENCE + ("sciences_ingenieur",) + COMMON),
    "sciences_physiques": (REGIONAL, SCIENCE + ("sciences_vie_terre",) + COMMON),
    "sciences_vie_terre": (REGIONAL, SCIENCE + ("sciences_vie_terre",) + COMMON),
    "sciences_agronomiques": (REGIONAL, SCIENCE + ("plant_animal_sciences",) + COMMON),
    "sciences_technologies_electriques": (TECH, SCIENCE + ("sciences_ingenieur",) + COMMON),
    "sciences_technologies_mecaniques": (TECH, SCIENCE + ("sciences_ingenieur",) + COMMON),
    "sciences_economiques": (REGIONAL, ECONOMICS + COMMON),
    "sciences_gestion_comptable": (REGIONAL, ECONOMICS + COMMON),
    "lettres": (("first_foreign_language", "mathematiques", "islamic_education"), LITERATURE + COMMON),
    "sciences_humaines": (("first_foreign_language", "mathematiques", "islamic_education"), LITERATURE + COMMON),
    "arts_appliques": (REGIONAL, ("graphic_design", "communication_multimedia_design", "environment_product_design") + COMMON),
    "langue arabe": (("first_foreign_language", "fiqh", "histoire_geographie"), ORIGINAL),
    "sciences de la charia": (("first_foreign_language", "arabe", "mathematiques", "documentation", "histoire_geographie"), ORIGINAL + ("fiqh_usul",)),
    "commerce": (REGIONAL, ("professional_project", "commercial_techniques", "client_relations", "statistics", "commercial_english", "management_it", "law", "philosophie", "second_foreign_language")),
    "comptabilité": (REGIONAL, ("professional_project", "business_accounting", "management_operations", "statistics", "management_it", "economics_law") + COMMON),
    "gestion administrative": (REGIONAL, ("professional_project", "internal_administration", "admin_external_relations", "statistics", "management_it", "economics_law") + COMMON),
    "logistique": (REGIONAL, ("professional_project", "mathematiques", "logistics_project", "warehouse_management", "production_stock_management", "english", "philosophie", "second_foreign_language")),
}


def exam_track(bac, code_bac):
    track = code_bac
    label = (bac or "").casefold().replace("–", "-")
    if label.startswith(("enseignement originel - ", "bac professionnel - ")):
        track = label.split(" - ", 1)[1]
    return track


# Coefficients for the general and technological streams (school candidates).
# Reference: https://jihawi.page/guides/coefficients-bac-maroc
# Professional streams: CROSP RSK 2025-2026, composite professional examination.
COEFFICIENTS = {
    "sciences_mathematiques_a": ((4, 2, 2, 2), (9, 7, 3, 2, 2)),
    "sciences_mathematiques_b": ((4, 2, 2, 2), (9, 7, 3, 2, 2)),
    "sciences_physiques": ((4, 2, 2, 2), (7, 7, 5, 2, 2)),
    "sciences_vie_terre": ((4, 2, 2, 2), (7, 5, 7, 2, 2)),
    "sciences_technologies_electriques": ((4, 2, 2), (7, 5, 8, 2, 2)),
    "sciences_technologies_mecaniques": ((4, 2, 2), (7, 5, 8, 2, 2)),
    "sciences_economiques": ((3, 2, 2, 3), (4, 6, 4, 3, 2, 2)),
    "sciences_gestion_comptable": ((3, 2, 2, 3), (4, 3, 6, 6, 2, 2)),
    "lettres": ((4, 1, 2), (4, 3, 3, 4)),
    "sciences_humaines": ((4, 1, 2), (3, 4, 4, 3)),
}

LEGACY_PAPERS = PAPERS.copy()
# Correct the paper lists where the published coefficient tables differ.
PAPERS["sciences_agronomiques"] = (REGIONAL, SCIENCE + ("sciences_vie_terre", "plant_animal_sciences") + COMMON)
COEFFICIENTS["sciences_agronomiques"] = ((4, 2, 2, 2), (7, 5, 5, 5, 2, 2))
PAPERS["arts_appliques"] = (("first_foreign_language", "arabe", "islamic_education", "mathematiques"),
                            ("communication_multimedia_design", "environment_design", "product_design") + COMMON)
COEFFICIENTS["arts_appliques"] = ((4, 2, 2, 2), (8, 5, 5, 2, 2))
PAPERS["langue arabe"] = (("first_foreign_language", "mathematiques", "histoire_geographie"), ORIGINAL)
COEFFICIENTS["langue arabe"] = ((3, 1, 3), (4, 5, 4, 2, 2))
PAPERS["sciences de la charia"] = (("first_foreign_language", "histoire_geographie", "arabic_linguistics", "inheritance_timekeeping"),
                                   ("tafsir_hadith", "arabic_literature", "fiqh_usul") + COMMON)
COEFFICIENTS["sciences de la charia"] = ((3, 2, 2, 2), (5, 4, 5, 2, 2))
for stream in ("commerce", "comptabilité", "gestion administrative"):
    PAPERS[stream] = (TECH, ("mathematiques", "professional_exam") + COMMON)
    COEFFICIENTS[stream] = ((3, 2, 2), (4, 10, 2, 2))
PAPERS["logistique"] = (TECH + ("mathematiques",), ("professional_exam",) + COMMON)
COEFFICIENTS["logistique"] = ((4, 4, 2, 2), (10, 2, 4))


def exam_coefficients(bac, code_bac):
    track = exam_track(bac, code_bac)
    if track not in COEFFICIENTS:
        return {}
    return {
        f"coeff:{stage}:{subject}": coefficient
        for stage, subjects, coefficients in zip(("regional", "national"), PAPERS[track], COEFFICIENTS[track])
        for subject, coefficient in zip(subjects, coefficients, strict=True)
    }


def exam_questions(bac, code_bac, automatic=False):
    papers = (PAPERS if automatic else LEGACY_PAPERS).get(exam_track(bac, code_bac))
    if papers is None:
        return {}
    return {
        f"{kind}:{stage}:{subject}": subject
        for stage, subjects in zip(("regional", "national"), papers)
        for subject in subjects
        for kind in ("note", "coeff")
    }

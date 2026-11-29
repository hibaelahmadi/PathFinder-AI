"""Documented public post-Bac pathways; never infer a competitive cutoff."""

ENSA = "https://ensa.uit.ac.ma/wp-content/uploads/2026/06/Note-ENSA_2026_2027.pdf"
CPGE = "https://cpge.ac.ma/CPGEPages/Cont/AccesCPGEPublics.aspx"
SM = ["sciences_mathematiques_a", "sciences_mathematiques_b"]
SCIENCE = SM + ["sciences_physiques", "sciences_vie_terre"]
TECH = SCIENCE + ["sciences_technologies_electriques", "sciences_technologies_mecaniques"]
CPGE_CENTRES = "https://www.cpge.ac.ma/documents/Cont/RapRentreeCPGE2425v.pdf"

# Each campus has its own published computing specialisation, rather than
# assuming every member of a network offers the same engineering degree.
ENSA_ROUTES = [
    ("PUB056", "Marrakech", "Computer Engineering / Data Science and AI", "https://ensa-marrakech.uca.ma/formations/formations-initiales/dsia/"),
    ("PUB057", "Safi", "Computer Engineering and Artificial Intelligence", "https://ensas.uca.ma/Annonce/DetailsAnnonce/2259"),
    ("PUB043", "Fès", "Computer Engineering", "https://ensaf.ac.ma/fil-info.php"),
    ("PUB097", "Tanger", "Computer Engineering", "https://ensat.ac.ma/Portail/genie-informatique/"),
    ("PUB136", "Kénitra", "Software Engineering, Big Data and Data Science", "https://ensa.uit.ac.ma/computer-engineering/"),
    ("PUB156", "Agadir", "Computer Engineering", "https://www.uiz.ac.ma/node/168"),
    ("PUB081", "Oujda", "Computer Engineering", "https://www.ump.ma/fr/ensao/genie-informatique"),
    ("PUB069", "Béni Mellal", "Artificial Intelligence and Cybersecurity", "https://ensabm.usms.ac.ma/iacs/"),
    ("PUB099", "Al Hoceima", "Computer Engineering / Business Intelligence", "https://ensah.ma/public/gi.php"),
    ("PUB108", "El Jadida", "Computer Engineering and Emerging Technologies", "https://www.ensaj.ucd.ac.ma/formation-initiale/"),
    ("PUB116", "Berrechid", "Computer Engineering / Information Systems and Big Data", "https://www-ensab.uh1.ac.ma/index.php/cycle-ingenieur"),
    ("PUB098", "Tétouan", "Computer Engineering", "https://ensa-tetouan.ac.ma/wp-content/uploads/2024/07/ENSA-TETOUAN-3.pdf"),
    ("PUB070", "Khouribga", "Computer Engineering / Computing and Data Engineering", "https://ensiasd.uiz.ac.ma/wp-content/uploads/2025/05/Notice-CNC-2025-VF-up-tawjihnet.pdf"),
]
CENTRES = [
    ("CPGE-PUB-MARRAKECH", "Lycée Ibn Timiya", "Marrakech"),
    ("CPGE-PUB-RABAT", "Lycée Moulay Youssef", "Rabat"),
    ("CPGE-PUB-CASA", "Lycée Mohammed V", "Casablanca"),
    ("CPGE-PUB-FES", "Lycée Moulay Idriss", "Fès"),
]


def institutions():
    rows = [
        dict(institution_id=code, name=f"CPGE – {name}", acronym="CPGE",
             city=city, sector="public", sector_detail="public", entity_type="etablissement_ou_institut",
             parent_name=None, address=None, source_id="CPGE-ACCESS", source_locator="Public CPGE",
             source_year="2024-2025", status="offre_publiee_campagne_a_confirmer",
             city_status="registre", notes="Confirm current centre intake.")
        for code, name, city in CENTRES
    ]
    rows += [
        dict(institution_id=code, name=name, acronym="FEG", city=city, sector="public",
             sector_detail="public", entity_type="etablissement_ou_institut", parent_name=parent,
             address=None, source_id=source_id, source_locator="Official university programme catalogue",
             source_year="2026", status="offre_publiee_campagne_a_confirmer", city_status="registre",
             notes="Public faculty; confirm current registration conditions.")
        for code, name, city, parent, source_id in [
            ("PUB-FEG-MARRAKECH", "Faculté d’Économie et de Gestion Marrakech", "Marrakech", "Université Cadi Ayyad", "UCA-FEG"),
            ("PUB-FEG-FES", "Faculté d’Économie et de Gestion Fès", "Fès", "Université Sidi Mohamed Ben Abdellah", "USMBA-TRANSITION"),
            ("PUB-FEG-TETOUAN", "Faculté d’Économie et de Gestion Tétouan", "Tétouan", "Université Abdelmalek Essaâdi", "UAE-FEG"),
        ]
    ]
    return rows


def records():
    programs, sources = [], {}

    def source(key, url, title, publisher):
        sources[key] = dict(source_id=key, url=url, title=title, publisher=publisher,
                            academic_year=None, checked_at="2026-11-28",
                            status="source_officielle_consultee")
        return key

    def add(pid, institution, city, title, duration, bac, primary, extra, details,
            degree="Engineering pathway", formula=None):
        programs.append(dict(
            program_id=pid, institution_id=institution, name=title, description=details,
            degree_type=degree, duration_months=duration, duration_scope="cycle_decrit",
            entry_route="post_bac", direct_post_bac=True, annual_cost=0,
            annual_cost_currency="MAD", accepted_bac_types=bac,
            required_subjects=["mathematiques", "physique_chimie"],
            interests=["informatique", "data_ia", "mathematiques", "ingenierie"],
            skills=["analyse", "raisonnement_logique", "programmation"],
            career_paths=["analyste_donnees", "developpeur_logiciel"],
            field="informatique", matching_status="editorial_provisoire",
            matching_basis="documented_curriculum_pathway",
            career_paths_status="pistes_editoriales_non_debouches_officiels",
            curriculum_summary=details, options=None, source_id=primary, source_ids=extra,
            source_locator="Published access and curriculum", academic_year="2026-2027",
            checked_at="2026-11-28", status="offre_publiee_campagne_a_confirmer",
            admissions_current_verified=False, application_requirements_verified=True,
            admission_formula=formula, application_open=None, accreditation_start=None,
            accreditation_end=None, accreditation_status="non_etablie",
            notes=details, admission_details=details, verified_city=city,
            exploration_visible=True,
        ))

    ensa_source = source("PUBLIC-ENSA-ACCESS", ENSA, "ENSA national admission circular 2026–2027", "Ministry of Higher Education")
    ensa_cutoff = source("ENSA-2026-REFERENCE", "https://www.tawjihnet.net/bac-preselection-ensa-maroc-2026-2027/", "Reported 2026 ENSA preselection thresholds by Bac stream", "Tawjihnet")
    for code, city, track, url in ENSA_ROUTES:
        sid = source("ROUTE-" + code, url, track, "ENSA " + city)
        add("P-6fd39fcdac2e87" if code == "PUB056" else "P-PUBLIC-" + code,
            code, city, "Integrated preparatory cycle → " + track, 60, TECH,
            ensa_source, [sid, ensa_cutoff],
            "Two preparatory years followed by three engineering years. Competitive written selection, Bac year and catchment area apply. Specialisation after the preparatory cycle depends on internal allocation; direct engineering-cycle entry is not offered after Bac.",
            formula="national75_regional25")
        programs[-1]["preselection_minimum_by_bac"] = {
            **dict.fromkeys(SM, 12), "sciences_physiques": 14, "sciences_vie_terre": 15,
            "sciences_technologies_electriques": 15, "sciences_technologies_mecaniques": 15,
        }

    cpge_source = source("CPGE-ACCESS", CPGE, "Public CPGE admission requirements", "Ministry of National Education")
    centres_source = source("CPGE-CENTRES", CPGE_CENTRES, "Public CPGE centre report", "Ministry of National Education")
    for code, name, city in CENTRES:
        add("P-" + code, code, city, "MPSI → MP (Mathematics and Physics)", 24, SM,
            cpge_source, [centres_source],
            "Two-year scientific preparatory route to competitive engineering-school entrance examinations, including computing and data pathways. Same-year Bac and age requirements apply; check current centre allocation and competitive selection.",
            degree="Preparatory classes")

    casa = source("ENSAM-CASA-ACCESS", "https://ensam-casa.ma/filieres/details?id=47", "Integrated preparatory cycle", "ENSAM Casablanca")
    casa_track = source("ENSAM-CASA-AI", "https://ensam-casa.ma/filieres/details?id=19", "Artificial intelligence and computer engineering", "ENSAM Casablanca")
    add("P-PUBLIC-PUB029", "PUB029", "Casablanca", "Integrated preparatory cycle → AI and Computer Engineering", 60, SM,
        casa, [casa_track], "Entry to the preparatory cycle is competitive. The engineering specialisation is selected later; confirm the annual admission rules and cutoff.")
    rabat = source("ENSAM-RABAT-DIGITAL", "https://ensam.um5.ac.ma/index.php/node/287", "Engineering programmes", "ENSAM Rabat")
    rabat_access = source("ENSAM-RABAT-ACCESS", "https://ensam.um5.ac.ma/Avis-aux-etudiants?page=1", "Admission and preparatory cycle notices", "ENSAM Rabat")
    add("P-PUBLIC-PUB010", "PUB010", "Rabat", "Integrated preparatory cycle → Data Science, AI and Digital Health", 60, SM,
        rabat, [rabat_access], "Digital engineering is a later specialisation, not direct engineering-cycle admission after Bac. Confirm the first-year competition, eligible streams and annual selection rules.")
    est = source("EST-SAFI-ACCESS", "https://www.ests.uca.ma/?p=6117", "DUT admission notice", "EST Safi")
    add("P-PUBLIC-PUB060", "PUB060", "Safi", "DUT Computer Engineering", 24, SM,
        est, [], "Direct post-Bac application to the DUT. Selection depends on the annual admission notice.", degree="DUT")
    fst = source("FSTG-ACCESS", "https://w.fstg-marrakech.ac.ma/", "2026–2027 baccalaureate admission", "FST Marrakech")
    fst_track = source("FSTG-LICENCE", "https://w.fstg-marrakech.ac.ma/licence.html", "Science and technology licences", "FST Marrakech")
    add("P-PUBLIC-PUB054", "PUB054", "Marrakech", "Science and technology common core → Mathematics and Computing Applied to Engineering", 36, SM,
        fst, [fst_track], "The published licence includes mathematics and computing applied to engineering. Apply to the appropriate post-Bac common core; confirm eligible streams, competitive selection and later specialisation.", degree="Licence in Science and Technology")
    medicine_access = source("MEDICINE-2026", "https://www.fmpc.ac.ma/wp-content/uploads/2026/06/Notre-FMP-FMD_2026-2027.pdf", "National medical faculties admission circular 2026–2027", "Ministry of Higher Education")
    medicine_cutoff = source("MEDICINE-CUTOFF-2026", "https://lematin.ma/enseignement/concours-de-medecine-voici-le-seuil-dadmission-pour-lannee-2026-2027/352025", "2026–2027 national preselection threshold announcement", "Le Matin")
    medicine_curriculum = source("MEDICINE-CURRICULUM", "https://fmpm.uca.ma/?page_id=7283", "Initial medical studies programme", "Faculty of Medicine and Pharmacy of Marrakech")
    for code, city, url in [
        ("PUB055", "Marrakech", "https://fmpm.uca.ma/?p=10454"),
        ("PUB006", "Rabat", "https://fmp.um5.ac.ma/node/concours_medecine_20262027"),
        ("PUB026", "Casablanca", "https://www.fmpc.ac.ma/concours-dacces-aux-facultes-de-medecine-de-pharmacie-et-de-medecine-dentaire-annee-universitaire-2026-2027/"),
        ("PUB042", "Fès", None),
        ("PUB068", "Béni Mellal", None),
        ("PUB080", "Oujda", None),
        ("PUB096", "Tanger", None),
        ("PUB126", "Errachidia", None),
        ("PUB153", "Agadir", None),
        ("PUB154", "Laâyoune", "https://fmpl.uiz.ac.ma/ent/index_concours.php"),
        ("PUB155", "Guelmim", None),
    ]:
        extra = [medicine_cutoff, medicine_curriculum]
        if url:
            extra.insert(0, source("MEDICINE-" + code, url, "Medical entrance competition 2026–2027", "Faculty of Medicine and Pharmacy, " + city))
        add("P-PUBLIC-MED-" + code, code, city, "Doctor of Medicine", 72,
            SCIENCE + ["sciences_agronomiques"], medicine_access, extra,
            "Public medical studies. For the 2026–2027 campaign, the reported national preselection threshold was 12/20 (75% national examination and 25% regional examination). Passing the written competition, available places, Bac year and geographical allocation rules remain mandatory. Check the rules for the next campaign.",
            degree="Doctor of Medicine", formula="national75_regional25")
        programs[-1].update(
            interests=["sante"],
            skills=["experimentation_scientifique", "analyse"],
            career_paths=["professionnel_sante"],
            required_subjects=["mathematiques", "physique_chimie", "sciences_vie_terre"],
            field="sante", preselection_minimum=12,
        )
    for code, city, field in [
        ("PUB055", "Marrakech", "Pharmacy"), ("PUB006", "Rabat", "Pharmacy"),
        ("PUB026", "Casablanca", "Pharmacy"), ("PUB042", "Fès", "Pharmacy"),
        ("PUB080", "Oujda", "Pharmacy"), ("PUB096", "Tanger", "Pharmacy"),
        ("PUB153", "Agadir", "Pharmacy"), ("PUB154", "Laâyoune", "Pharmacy"),
        ("PUB007", "Rabat", "Dental Medicine"), ("PUB027", "Casablanca", "Dental Medicine"),
        ("PUB042", "Fès", "Dental Medicine"),
    ]:
        pid = "P-6fce2dd7b4a6f0" if code == "PUB055" else "P-PUBLIC-" + field.replace(" ", "-").upper() + "-" + code
        add(pid, code, city, "Doctor of " + field, 72,
            SCIENCE + ["sciences_agronomiques"], medicine_access, [medicine_cutoff],
            "Public post-Baccalaureate programme listed in the national 2026–2027 competition. The preselection threshold was 12/20; written examination and geographical allocation apply.",
            degree="Doctor of " + field, formula="national75_regional25")
        programs[-1].update(interests=["sante"], skills=["experimentation_scientifique", "analyse"],
                            career_paths=["professionnel_sante"], field="sante",
                            required_subjects=["mathematiques", "physique_chimie", "sciences_vie_terre"],
                            preselection_minimum=12)
    encg_notice = source("ENCG-2026-NATIONAL", "https://www.enssup.gov.ma/storage/espace%20etudiant/2026/notes/Note%20ENCG_2026_2027.pdf", "National ENCG admission circular 2026–2027", "Ministry of Higher Education")
    encg_access = source("ENCG-CASA-ENTRY", "https://www.encgcasa.ma/etudiant/admission-%C3%A0-lencg/", "ENCG entry requirements", "ENCG Casablanca")
    encg_cutoff = source("ENCG-2026-REFERENCE", "https://www.tawjihnet.net/preselection-seuil-concours-encg-tafem-2026-2027/", "Reported 2026 TAFEM preselection thresholds by Bac stream", "Tawjihnet")
    encg_bac = SCIENCE + ["sciences_agronomiques", "sciences_economiques", "sciences_gestion_comptable"]
    for code, city in [
        ("PUB030", "Casablanca"), ("PUB044", "Fès"), ("PUB058", "Marrakech"),
        ("PUB071", "Béni Mellal"), ("PUB083", "Oujda"), ("PUB100", "Tanger"),
        ("PUB109", "El Jadida"), ("PUB117", "Settat"), ("PUB128", "Meknès"),
        ("PUB138", "Kénitra"), ("PUB158", "Agadir"), ("PUB159", "Dakhla"),
    ]:
        add("P-f3862052f5b28c" if code == "PUB058" else "P-PUBLIC-ENCG-" + code,
            code, city, "ENCG Diploma in Commerce and Management", 60, encg_bac,
            encg_notice, [encg_access, encg_cutoff], "National TAFEM competition; preselection depends on Bac stream and the annual threshold. Final admission and allocation depend on examination results.", degree="ENCG Diploma", formula="national75_regional25")
        programs[-1].update(interests=["commerce_gestion", "economie_finance"], field="commerce_gestion",
                            skills=["analyse", "communication", "organisation"], career_paths=["analyste_financier", "responsable_marketing", "chef_projet"], required_subjects=["mathematiques"])
        programs[-1]["preselection_minimum_by_bac"] = {
            **dict.fromkeys(SM, 12), "sciences_economiques": 12, "sciences_gestion_comptable": 12,
            "sciences_physiques": 13.8, "sciences_vie_terre": 13.8,
        }
    uh2 = source("UH2C-2026-LICENCES", "https://preins2.univh2c.ma/etabs/liste/o", "2026 undergraduate pre-enrolment programme list", "Hassan II University Casablanca")
    def licence(code, city, slug, title, interests, bac, src, skills, careers):
        add("P-PUBLIC-LIC-" + code + "-" + slug, code, city, title, 36, bac, src, [],
            "Published initial undergraduate programme. Confirm the qualifying Bac stream, geographical allocation and current registration conditions.", degree="Licence")
        programs[-1].update(interests=interests, field=interests[0], skills=skills, career_paths=careers, required_subjects=None)
    for code, city in [("PUB017", "Casablanca"), ("PUB018", "Casablanca"), ("PUB019", "Mohammedia")]:
        for slug, title, tags, careers in [
            ("LAW-PUB", "Licence in Public Law", ["droit"], ["juriste"]),
            ("LAW-PRI", "Licence in Private Law", ["droit"], ["juriste"]),
            ("ECO", "Licence in Economics", ["economie_finance"], ["analyste_financier"]),
            ("MGMT", "Licence in Management", ["commerce_gestion"], ["chef_projet", "responsable_marketing"]),
        ]:
            licence(code, city, slug, title, tags, None, uh2, ["analyse", "expression_ecrite"], careers)
    for code in ("PUB023", "PUB024"):
        for slug, title, tags, streams in [
            ("CS", "Licence in Computer Science", ["informatique", "data_ia"], SCIENCE),
            ("MATH", "Licence in Mathematics", ["mathematiques"], SCIENCE),
            ("PHYS", "Licence in Physics", ["physique"], SCIENCE),
            ("CHEM", "Licence in Chemistry", ["physique"], SCIENCE),
            ("BIO", "Licence in Biology", ["biologie"], SCIENCE),
            ("GEO", "Licence in Geology", ["environnement", "biologie"], SCIENCE),
        ]:
            licence(code, "Casablanca", slug, title, tags, None, uh2, ["analyse", "experimentation_scientifique"], [])
    for code in ("PUB020", "PUB021"):
        for slug, title, tags in [("EN", "Licence in English Studies", ["lettres_langues"]), ("FR", "Licence in French Studies", ["lettres_langues"]), ("HIST", "Licence in History and Heritage", ["sciences_humaines"])]:
            licence(code, "Casablanca", slug, title, tags, None, uh2, ["expression_ecrite", "langues_etrangeres"], ["enseignant"])
    rabat_law = source("UM5-AGDAL-LAW", "https://fsjes-agdal.um5.ac.ma/sites/default/files/2026-05/Ordre%20de%20passage%20s2%20s4%20s6%20Tn.pdf", "2026 undergraduate examination schedule", "Mohammed V University")
    licence("PUB001", "Rabat", "LAW-ECO", "Licence in Law and Economics", ["droit", "economie_finance"], None, rabat_law, ["analyse"], ["juriste"])

    # Public universities: use university-level or faculty-level published
    # initial degree catalogues; never assume a programme exists merely
    # because a faculty exists. A later specialisation is a pathway.
    def group(code, city, src, entries):
        for slug, title, tags in entries:
            careers = []
            skills = ["analyse"]
            if "droit" in tags:
                careers = ["juriste"]
                skills += ["expression_ecrite"]
            elif "commerce_gestion" in tags or "economie_finance" in tags:
                careers = ["chef_projet", "analyste_financier"]
                skills += ["organisation"]
            elif "lettres_langues" in tags or "sciences_humaines" in tags:
                skills += ["expression_ecrite", "langues_etrangeres"]
                careers = ["enseignant"]
            elif "informatique" in tags or "data_ia" in tags:
                careers = ["developpeur_logiciel", "analyste_donnees"]
                skills += ["programmation"]
            elif "biologie" in tags:
                careers = ["biologiste", "chercheur_scientifique"]
                skills += ["experimentation_scientifique"]
            licence(code, city, slug, "Licence – " + title, tags, None, src, skills, careers)
            # A catalogue listing alone is not a verified current intake.
            programs[-1]["application_requirements_verified"] = False
            programs[-1]["academic_year"] = {
                "USMBA-2023-CATALOGUE": "2023-2024",
                "UAE-INITIAL": "2023-2024",
                "UM5-LAW-ECON": "2025-2026",
                "UM5-LANGUAGE": "2025-2026",
                "UCD-SCI-2026": "2026-2027",
                "UH1-LAW": "2026-2027",
            }.get(src)
            subjects = set()
            if set(tags) & {"informatique", "data_ia", "mathematiques", "economie_finance"}: subjects.add("mathematiques")
            if set(tags) & {"physique", "ingenierie"}: subjects.add("physique_chimie")
            if "biologie" in tags: subjects.add("sciences_vie_terre")
            programs[-1]["required_subjects"] = sorted(subjects) or None

    LAW = [("LAW-PUB", "Public Law", ["droit"]), ("LAW-PRI", "Private Law", ["droit"])]
    ECON = [("ECO", "Economics", ["economie_finance"]), ("MGMT", "Management", ["commerce_gestion"])]
    LANG = [("EN", "English Studies", ["lettres_langues"]), ("FR", "French Studies", ["lettres_langues"])]
    HUMAN = [("HIST", "History and Heritage", ["sciences_humaines"]), ("GEO", "Geography", ["sciences_humaines", "environnement"])]
    SCI = [
        ("CS", "Computer Science", ["informatique", "data_ia"]), ("MATH", "Mathematics", ["mathematiques"]),
        ("PHYS", "Physics", ["physique"]), ("CHEM", "Chemistry", ["physique"]),
        ("BIO", "Biology", ["biologie"]), ("GEO", "Geology", ["environnement"]),
    ]
    um5 = source("UM5-LAW-ECON", "https://www.um5.ac.ma/um5/node/1098", "Open-access law, economics and management licence pathways 2025–2026", "Mohammed V University")
    sale = source("UM5-SALE-LIC", "https://fsjes-sale.um5.ac.ma/licence", "National common cores and licence pathways", "FSJES Salé")
    for code, city, src in [("PUB001", "Rabat", um5), ("PUB002", "Rabat", um5), ("PUB003", "Salé", sale)]:
        group(code, city, src, LAW + ECON)
    rabat_letters = source("UM5-LANGUAGE", "https://www.um5.ac.ma/um5/node/1095", "Arts and humanities licence catalogue 2025–2026", "Mohammed V University")
    group("PUB004", "Rabat", rabat_letters, LANG + HUMAN + [("AR", "Arabic Studies", ["lettres_langues"])])

    uca_law = source("UCA-LAW", "https://fsjpm.uca.ma/systeme-pedagogique/", "Initial law studies and licence structure", "Faculty of Legal and Political Sciences Marrakech")
    group("PUB049", "Marrakech", uca_law, [("LAW", "Law", ["droit"])])
    uca_feg = source("UCA-FEG", "https://fegm.uca.ma/formation-initiale/licence/", "Initial economics and management licences", "Faculty of Economics and Management Marrakech")
    group("PUB-FEG-MARRAKECH", "Marrakech", uca_feg, ECON)
    uca_letters = source("UCA-LETTERS", "https://flsh.uca.ma/", "Departments and licence pathways", "Faculty of Letters and Humanities Marrakech")
    group("PUB051", "Marrakech", uca_letters, LANG + HUMAN + [("ISLAM", "Islamic Studies", ["sciences_humaines"])])
    ks = source("UCA-KELAA-FINANCE", "https://www.uca.ma/fr/formations/formation-initiale/finance-et-banque-2", "Initial finance and banking licence", "Cadi Ayyad University")
    group("PUB050", "EL Kelâa des Sraghna", ks, [("FIN", "Finance and Banking", ["economie_finance"])])

    fsdm = source("USMBA-2023-CATALOGUE", "https://www.usmba.ac.ma/~usmba2/new/wp-content/uploads/sites/4/2026/01/Offre-de-formation-2023-2024.pdf", "University initial licence catalogue 2023–2024; current offer to confirm", "USMBA Fès")
    group("PUB039", "Fès", fsdm, [
        ("CS", "MIP – Computer Engineering", ["informatique", "data_ia"]),
        ("MATH", "Applied Mathematics", ["mathematiques"]), ("BIO", "Biosciences", ["biologie"]),
        ("CHEM", "Analytical Chemistry and Environment", ["physique", "environnement"]),
        ("GEO", "Environmental Geosciences", ["environnement"]),
        ("PHYS", "Electronic Systems", ["physique", "ingenierie"]),
    ])
    group("PUB037", "Fès", fsdm, LANG + HUMAN + [("AR", "Arabic Studies", ["lettres_langues"]), ("SOC", "Sociology", ["sciences_humaines"]), ("PSY", "Psychology", ["sciences_humaines"])])
    group("PUB038", "Fès", fsdm, [("FR", "French Studies", ["lettres_langues"])])
    fes_law = source("USMBA-TRANSITION", "https://fsjes.usmba.ac.ma/", "2026 transition to the faculties of law and economics", "USMBA Fès")
    group("PUB036", "Fès", fes_law, LAW)
    group("PUB-FEG-FES", "Fès", fes_law, ECON)
    oujda = source("UMP-LICENCE", "https://www.ump.ma/index.php/fr/licence-detude-fondamentale-lef", "Initial licence catalogue", "Mohammed First University")
    group("PUB078", "Oujda", oujda, SCI)
    group("PUB076", "Oujda", oujda, [("LAW", "Legal Sciences", ["droit"]), ("ECO-MGMT", "Economics and Management", ["economie_finance", "commerce_gestion"])])
    group("PUB077", "Oujda", oujda, LANG + HUMAN + [("AR", "Arabic Studies", ["lettres_langues"]), ("SOC", "Sociology", ["sciences_humaines"])])

    umi = source("UMI-INITIAL", "https://www.umi.ac.ma/offre-de-formation-initiale/", "Initial degree catalogue by faculty", "Moulay Ismaïl University")
    group("PUB123", "Meknès", umi, [("CS", "Computer Engineering", ["informatique", "data_ia"]), ("MATH", "Mathematics and Applications", ["mathematiques"]), ("BIO", "Cell Biology and Human Physiology", ["biologie"]), ("CHEM", "Applied Physical Chemistry and Environment", ["physique", "environnement"]), ("GEO", "Geosciences and Engineering Geology", ["environnement"]), ("PHYS", "Electronics and Systems", ["physique", "ingenierie"])])
    group("PUB122", "Meknès", umi, [("AR", "Arabic Linguistics and Communication", ["lettres_langues"]), ("EN", "Cultural Studies", ["lettres_langues"]), ("GEO", "Geography and Spatial Planning", ["sciences_humaines", "environnement"]), ("PHIL", "Philosophy", ["sciences_humaines"])])
    group("PUB121", "Meknès", umi, [("LAW", "Law", ["droit"]), ("ECO", "International Economics", ["economie_finance"]), ("MGMT", "Human Resource Management", ["commerce_gestion"]), ("FIN", "Accounting, Finance and Taxation", ["commerce_gestion", "economie_finance"])])

    uit_science = source("UIT-SCI", "https://fs.uit.ac.ma/licence-nouvelle-generation/", "National common cores and new-generation licences", "Faculty of Sciences Kénitra")
    group("PUB135", "Kénitra", uit_science, [("CS", "MIP – Fundamental Computer Science", ["informatique", "data_ia"]), ("MATH", "MIP – Mathematics and Applications", ["mathematiques"]), ("PHYS", "PC – Fundamental and Applied Physics", ["physique"]), ("CHEM", "PC – Chemistry and Applications", ["physique"]), ("BIO", "BCG – Biosciences", ["biologie"]), ("GEO", "BCG – Georesources", ["environnement"])])
    uit_econ = source("UIT-ECON", "https://feg.uit.ac.ma/licence-nouvelle-generation/", "New-generation initial licences", "Faculty of Economics and Management Kénitra")
    group("PUB132", "Kénitra", uit_econ, ECON)
    uit_law = source("UIT-LAW", "https://www.uit.ac.ma/faculte-des-sciences-juridiques-et-politiques/", "Law faculty initial degree catalogue", "Ibn Tofaïl University")
    group("PUB131", "Kénitra", uit_law, [("LAW", "Law in French", ["droit"])])
    uit_letters = source("UIT-LETTERS", "https://www.uit.ac.ma/faculte-des-langues-des-lettres-et-des-arts/", "Languages, letters and arts licence catalogue", "Ibn Tofaïl University")
    group("PUB133", "Kénitra", uit_letters, [("LANG", "Languages and Literature", ["lettres_langues"])])
    uit_human = source("UIT-HUMAN", "https://fshs.uit.ac.ma/", "Humanities and social sciences faculty", "Ibn Tofaïl University")
    group("PUB134", "Kénitra", uit_human, [("PSY", "Psychology", ["sciences_humaines"]), ("SOC", "Sociology", ["sciences_humaines"])])

    uiz = source("UIZ-INITIAL", "https://www.uiz.ac.ma/index.php/formation/diplome/ltcn", "National common-core licence catalogue", "Ibn Zohr University")
    group("PUB148", "Agadir", uiz, [("CS", "Software Engineering and Computing Technologies", ["informatique"]), ("DATA", "Data Science", ["data_ia", "informatique"]), ("MATH", "Mathematics and Applications", ["mathematiques"]), ("PHYS", "Modern Physics", ["physique"]), ("BIO", "Aquatic Systems and Aquaculture", ["biologie", "environnement"])])
    group("PUB143", "Agadir", uiz, [("LAW", "Political Institutions and Public Action", ["droit", "sciences_humaines"]), ("MGMT", "Human Resource Management", ["commerce_gestion"])])
    group("PUB144", "Ait Melloul", uiz, [("MGMT", "Marketing and Management of Organisations", ["commerce_gestion"])])
    group("PUB145", "Guelmim", uiz, [("FIN", "Financial Engineering", ["economie_finance"]), ("MGMT", "Human Resource Management", ["commerce_gestion"])])
    group("PUB146", "Agadir", uiz, [("LANG", "Literature, Language and Communication", ["lettres_langues"]), ("AMAZ", "Amazigh Literature", ["lettres_langues"])])
    group("PUB149", "Ait Melloul", uiz, [("MATH", "Applied Mathematics", ["mathematiques"]), ("CS", "Embedded Computer Systems", ["informatique", "ingenierie"])])

    jadida = source("UCD-SCI-2026", "https://www.fs.ucd.ac.ma/cycle-licence-accreditation/", "2026–2027 licence accreditation catalogue", "Faculty of Sciences El Jadida")
    group("PUB106", "El Jadida", jadida, SCI)
    jadida_law = source("UCD-ENTRY-2026", "https://www.ucd.ac.ma/espace-etudiant/preinscription/", "2026–2027 undergraduate pre-enrolment", "Chouaib Doukkali University")
    jadida_law_detail = source("UCD-FSJES-LIST", "https://www.wadifapublic.ma/fr/tawjih/fsjes-eljadida", "Faculty programme overview; verify current offerings", "Wadifa Public")
    group("PUB104", "El Jadida", jadida_law, [("LAW", "Law in Arabic", ["droit"]), ("ECO-MGMT", "Economics and Management", ["economie_finance", "commerce_gestion"])])
    for programme in programs[-2:]:
        programme["source_ids"].append(jadida_law_detail)
    jadida_letters = source("UCD-LETTERS", "https://www.flshj.ucd.ac.ma/formations/filieres-accredites/", "Accredited letters and humanities programmes", "Faculty of Letters and Humanities El Jadida")
    group("PUB105", "El Jadida", jadida_letters, [("FR", "French Studies", ["lettres_langues"])])
    usms = source("USMS-LICENCE", "https://www.usms.ac.ma/en/node/603", "University programme catalogue", "Sultan Moulay Slimane University")
    group("PUB064", "Béni Mellal", usms, LANG + [("PHIL", "Philosophy", ["sciences_humaines"]), ("GEO", "Geography and Environment", ["sciences_humaines", "environnement"]), ("AR", "Arabic Studies", ["lettres_langues"])])
    group("PUB063", "Béni Mellal", usms, [("ECO", "Economic Policies", ["economie_finance"])])
    settat_econ = source("UH1-ECON", "https://feg.uh1.ac.ma/licences/", "Economics and management licence pathways", "Faculty of Economics and Management Settat")
    group("PUB113", "Settat", settat_econ, ECON)
    settat_law = source("UH1-LAW", "https://preinscription.uh1.ac.ma/preinscription/FSJP.html", "2026–2027 law licence pre-enrolment", "Hassan First University")
    group("PUB112", "Settat", settat_law, [("LAW", "Private Law in French", ["droit"])])
    uae = source("UAE-INITIAL", "https://www.uae.ac.ma/sites/default/files/2024-03/offre-de-formation-initiale-2023-2024.pdf", "Initial university catalogue 2023–2024; current offer to confirm", "Abdelmalek Essaâdi University")
    group("PUB088", "Tanger", uae, LAW)
    group("PUB089", "Tétouan", uae, LAW)
    uae_feg = source("UAE-FEG", "https://www.uae.ac.ma/etablissements/feg-tetouan", "Economics and management faculty", "Abdelmalek Essaâdi University")
    group("PUB-FEG-TETOUAN", "Tétouan", uae_feg, ECON)
    tetouan_science = source("UAE-SCI", "https://fs.uae.ac.ma/licences.php", "Science licence catalogue", "Faculty of Sciences Tétouan")
    group("PUB091", "Tétouan", tetouan_science, [("BIO", "Biotechnology and Environmental Sciences", ["biologie", "environnement"]), ("CS", "Computer Engineering and Software Development", ["informatique", "data_ia"]), ("MATH", "Mathematical and Statistical Modelling", ["mathematiques"]), ("CHEM", "Analytical Chemistry and Quality Control", ["physique"]), ("PHYS", "Mechanical and Energy Engineering", ["physique", "ingenierie"])])
    group("PUB090", "Tétouan", uae, LANG)
    group("PUB022", "Mohammedia", uh2, LANG + HUMAN + [("AR", "Arabic Studies", ["lettres_langues"]), ("SOC", "Sociology", ["sciences_humaines"]), ("PSY", "Psychology", ["sciences_humaines"])])
    return programs, list(sources.values())

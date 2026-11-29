export const fields: Record<string, [string, string]> = {
    bac: ['Baccalaureate stream', 'Which Moroccan baccalaureate stream are you in?'],
    precision_bac: ['Mathematics option', 'Are you in Mathematics A or Mathematics B?'],
    examen_national: ['National exam', 'What was your national exam grade out of 20?'],
    examen_regional: ['Regional exam', 'What was your regional exam grade out of 20?'],
    ville_souhaitee: ['Preferred city', 'Which city would you like to study in?'],
    mobilite: ['Willing to relocate', 'Would you be willing to study in another city?'],
    autres_villes: ['Other cities', 'Which other cities would you consider?'],
    interets: ['Interests', 'Which subjects or activities interest you?'],
    precision_interets: ['Interest details', 'Can you give an example of an activity you enjoy?'],
    competences_declarees: ['Skills', 'What are you good at?'],
    objectif: ['Career goal', 'Which career or field would you like to explore?'],
    budget_annuel_max: ['Annual tuition budget', 'What is your maximum annual tuition budget in MAD, excluding registration, housing and transport?'],
    type_etablissement: ['Institution preference', 'Would you prefer a public institution, a private institution, or both?'],
}
const subjects: Record<string, string> = {
    mathematiques: 'Mathematics', physique_chimie: 'Physics and chemistry',
    sciences_vie_terre: 'Life and earth sciences', sciences_ingenieur: 'Engineering sciences',
    informatique: 'Computer science', economie: 'Economics', comptabilite: 'Accounting',
    francais: 'French', anglais: 'English', arabe: 'Arabic', histoire_geographie: 'History and geography',
    philosophie: 'Philosophy',
}
export function fieldLabel(code: string) {
    const subject = code.split(':').at(-1) ?? code
    return fields[code]?.[0] ?? subjects[subject] ?? subject.replaceAll('_', ' ')
}
export function questionText(code: string, fallback: string) {
    const [kind, stage, subject] = code.split(':')
    if (subject && (kind === 'note' || kind === 'coeff')) {
        return `What is your ${kind === 'note' ? 'grade out of 20' : 'coefficient'} for ${fieldLabel(code)} in the ${stage} exam?`
    }
    if (code.startsWith('note:')) return `What is your grade in ${fieldLabel(code)} out of 20?`
    if (code === 'precision_interets' && fallback.includes('informatique')) return 'What interests you about computing, such as programming, networks or data?'
    if (code === 'precision_interets' && fallback.includes('biologie')) return 'What interests you about biology, such as health, research or the environment?'
    return fields[code]?.[1] ?? fallback
}

const choiceLabels: Record<string, string> = {
    'Sciences mathématiques A': 'Mathematical Sciences A',
    'Sciences mathématiques B': 'Mathematical Sciences B',
    'Sciences physiques': 'Physical Sciences',
    'Sciences de la vie et de la Terre': 'Life and Earth Sciences',
    'Sciences agronomiques': 'Agricultural Sciences',
    'Sciences économiques': 'Economic Sciences',
    'Sciences de gestion comptable': 'Accounting and Management Sciences',
    'Sciences et technologies électriques': 'Electrical Science and Technology',
    'Sciences et technologies mécaniques': 'Mechanical Science and Technology',
    'Lettres': 'Literature',
    'Sciences humaines': 'Humanities',
    'Arts appliqués': 'Applied Arts',
    'Enseignement originel - Langue arabe': 'Traditional Education – Arabic Language',
    'Enseignement originel - Sciences de la charia': 'Traditional Education – Islamic Law',
    'Bac professionnel - Commerce': 'Vocational Baccalaureate – Commerce',
    'Bac professionnel - Comptabilité': 'Vocational Baccalaureate – Accounting',
    'Bac professionnel - Gestion administrative': 'Vocational Baccalaureate – Administrative Management',
    'Bac professionnel - Logistique': 'Vocational Baccalaureate – Logistics',
    oui: 'Yes',
    non: 'No',
    'je ne sais pas': 'Not sure',
    public: 'Public',
    prive: 'Private',
    'privé': 'Private',
    'sans préférence': 'No preference',
    "informatique": "Computing",
    "data_ia": "Data and AI",
    "mathematiques": "Mathematics",
    "physique": "Physics",
    "biologie": "Biology",
    "sante": "Health",
    "ingenierie": "Engineering",
    "commerce_gestion": "Business and management",
    "economie_finance": "Economics and finance",
    "droit": "Law",
    "lettres_langues": "Literature and languages",
    "sciences_humaines": "Social sciences",
    "arts_design": "Arts and design",
    "education": "Education",
    "environnement": "Environment",
    "tourisme_hotellerie": "Tourism and hospitality",
    "agriculture": "Agriculture",
    "analyse": "Analysis",
    "raisonnement_logique": "Logical reasoning",
    "resolution_problemes": "Problem solving",
    "programmation": "Programming",
    "analyse_statistique": "Statistical analysis",
    "recherche_documentaire": "Documentary research",
    "experimentation_scientifique": "Scientific experimentation",
    "communication": "Communication",
    "travail_equipe": "Teamwork",
    "organisation": "Organisation",
    "creativite": "Creativity",
    "gestion_projet": "Project management",
    "expression_ecrite": "Written expression",
    "langues_etrangeres": "Foreign languages",
    "analyste_donnees": "Data analyst",
    "developpeur_logiciel": "Software developer",
    "ingenieur_informatique": "Computer engineer",
    "analyste_cybersecurite": "Cybersecurity analyst",
    "administrateur_reseaux": "Network administrator",
    "biologiste": "Biologist",
    "technicien_laboratoire": "Laboratory technician",
    "chercheur_scientifique": "Scientific researcher",
    "analyste_financier": "Financial analyst",
    "responsable_marketing": "Marketing manager",
    "chef_projet": "Project manager",
    "enseignant": "Teacher",
    "professionnel_sante": "Health professional",
    "ingenieur_industriel": "Industrial engineer",
    "juriste": "Legal professional",
    "designer_graphique": "Graphic designer"
}
export function choiceLabel(value: string) {
    return value.split(', ').map(item => choiceLabels[item] ?? item).join(', ')
}

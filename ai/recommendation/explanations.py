"""Explications fondées sur les informations disponibles."""


def generate_explanations(student, program):
    explanations = []

    # Intérêts communs.
    interests = student.get("interests")
    program_interests = program.get("interests")

    if interests is not None and program_interests:
        common = set(interests) & set(program_interests)

        if common:
            explanations.append(
                f"Your interests match this program: {', '.join(sorted(common))}."
            )

    # Points forts scolaires, uniquement avec des notes connues.
    grades = student.get("grades") or {}
    subjects = program.get("required_subjects") or []

    strengths = [
        subject
        for subject in subjects
        if grades.get(subject) is not None
        and grades[subject] >= 14
    ]

    if strengths:
        explanations.append(
            f"Your strong grades support this choice: {', '.join(strengths)}."
        )

    # Compétences communes.
    skills = student.get("skills")
    program_skills = program.get("skills")

    if skills is not None and program_skills:
        common = set(skills) & set(program_skills)

        if common:
            explanations.append(
                f"Your relevant skills include: {', '.join(sorted(common))}."
            )

    # Objectif professionnel.
    goal = student.get("career_goal")
    career_paths = program.get("career_paths") or []

    if goal and goal in career_paths:
        explanations.append(
            f"This program aligns with your career goal: {goal}."
        )

    # Préférence d'établissement.
    preferred_type = student.get("preferred_type")

    if (
        preferred_type is not None
        and preferred_type == program.get("type")
    ):
        explanations.append(
            "The institution type matches your preference."
        )

    if not explanations:
        explanations.append(
            "The available information does not establish a positive match."
        )

    return explanations

# PathFinder AI — Student Orientation Questionnaire

## Overview

The PathFinder AI questionnaire collects academic, personal
and professional information from Moroccan students to help
them identify suitable higher education opportunities after
obtaining their baccalaureate.

It generates a structured student profile used by the P5
recommendation engine to provide personalized academic
recommendations.

## Main Features

- Interactive questionnaire in English.
- Moroccan baccalaureate stream selection.
- National and regional examination grades.
- Automatic selection of examination subjects.
- Automatic subject coefficients.
- Decimal grade input.
- Academic interest selection.
- Skills assessment.
- Career objective selection.
- Preferred city and mobility preferences.
- Public and private institution preferences.
- Annual tuition budget selection.
- Answer review and correction.
- Student profile confirmation.
- Integration with the recommendation engine.

## Module Structure

| File | Description |
|---|---|
| `chatbot.py` | Terminal-based questionnaire |
| `questionnaire.py` | Questionnaire logic and session management |
| `exam_subjects.py` | Examination subjects and coefficients |
| `serie_bac.py` | Baccalaureate stream recognition |
| `validation_profil.py` | Student profile validation |
| `saisie_notes.py` | Subject grade validation |
| `interets_gemini.py` | AI-assisted interest classification |
| `competences_gemini.py` | AI-assisted skill classification |
| `objectif_gemini.py` | AI-assisted career goal classification |
| `mobilite_gemini.py` | AI-assisted mobility interpretation |
| `gemini_config.py` | Gemini configuration |
| `prompts/` | AI system prompts |
| `test_*.py` | Automated unit tests |

## Questionnaire Workflow

```mermaid
flowchart TD
    A[Start questionnaire] --> B[Baccalaureate stream]
    B --> C[Academic interests and preferences]
    C --> D[Examination grades]
    D --> E[Review saved answers]
    E --> F{Confirm profile?}
    F -->|No| G[Correct answers]
    G --> E
    F -->|Yes| H[Student profile]
    H --> I[Personalized recommendations]
```

## Student Information

The questionnaire collects information in five main
categories:

| Category | Information |
|---|---|
| Academic background | Baccalaureate stream and examination grades |
| Interests | Preferred subjects, fields and activities |
| Skills | Student competencies and abilities |
| Career objective | Desired profession or career domain |
| Study preferences | City, mobility, institution type and budget |

## Baccalaureate Streams

Students select their baccalaureate stream from the
available Moroccan education pathways.

Supported streams include:

- Mathematical Sciences A.
- Mathematical Sciences B.
- Physical Sciences.
- Life and Earth Sciences.
- Agricultural Sciences.
- Electrical Engineering Sciences and Technologies.
- Mechanical Engineering Sciences and Technologies.
- Economic Sciences.
- Accounting and Management Sciences.
- Literature.
- Humanities.
- Applied Arts.
- Traditional Education — Arabic Language.
- Traditional Education — Sharia Sciences.
- Professional Baccalaureate — Commerce.
- Professional Baccalaureate — Accounting.
- Professional Baccalaureate — Administrative Management.
- Professional Baccalaureate — Logistics.

Each supported stream is associated with its corresponding
regional and national examination subjects.

## Adaptive Academic Questions

The questionnaire dynamically adapts academic questions
according to the selected baccalaureate stream.

Students are asked only about subjects applicable to their
regional and national examinations.

For example:

### Mathematical Sciences A

Regional examination subjects:

| Subject | Coefficient |
|---|---:|
| First Foreign Language | 4 |
| Arabic | 2 |
| Islamic Education | 2 |
| History and Geography | 2 |

National examination subjects:

| Subject | Coefficient |
|---|---:|
| Mathematics | 9 |
| Physics and Chemistry | 7 |
| Life and Earth Sciences | 3 |
| Philosophy | 2 |
| Second Foreign Language | 2 |

### Mathematical Sciences B

National examination subjects:

| Subject | Coefficient |
|---|---:|
| Mathematics | 9 |
| Physics and Chemistry | 7 |
| Engineering Sciences | 3 |
| Philosophy | 2 |
| Second Foreign Language | 2 |

Examination subjects and coefficients are defined in
`exam_subjects.py`.

The coefficient tables should be maintained according to
the applicable Moroccan examination regulations.

## Examination Grades

Students provide:

- Overall national examination grade.
- Overall regional examination grade.
- Individual regional examination subject grades.
- Individual national examination subject grades.

All grades must be between 0 and 20.

Decimal grades are supported.

Examples:

```text
15
16.25
17.50
18.75
```

A grade of zero is a valid academic result and is not
treated as missing information.

## Automatic Subject Coefficients

Subject coefficients are automatically assigned according
to the selected baccalaureate stream and examination type.

Students do not need to enter or modify coefficients.

For example:

```json
{
  "national:mathematiques": {
    "grade": 17.5,
    "coefficient": 9
  },
  "national:physique_chimie": {
    "grade": 16.25,
    "coefficient": 7
  }
}
```

Changing the baccalaureate stream invalidates dependent
academic answers so that the questionnaire can request
the appropriate examination subjects.

## Academic Interests

Students select their preferred academic fields from
standardized options.

Available interest categories include:

- Computer Science.
- Data and Artificial Intelligence.
- Mathematics.
- Physics.
- Biology.
- Health.
- Engineering.
- Business and Management.
- Economics and Finance.
- Law.
- Literature and Languages.
- Humanities.
- Arts and Design.
- Education.
- Environmental Sciences.
- Tourism and Hospitality.
- Agriculture.

Additional questions help identify activities related
to the selected interests.

Interest categories are converted into standardized
codes compatible with the academic catalogue and
recommendation engine.

## Student Skills

Students can declare skills such as:

- Analysis.
- Logical reasoning.
- Problem-solving.
- Programming.
- Statistical analysis.
- Scientific experimentation.
- Communication.
- Teamwork.
- Organization.
- Creativity.
- Project management.
- Written expression.
- Foreign languages.

These competencies are used by the recommendation engine
to evaluate compatibility with academic programs.

## Career Objective

Students select a professional objective from available
career categories.

Examples include:

- Software engineer.
- Data analyst.
- Artificial intelligence specialist.
- Engineer.
- Healthcare professional.
- Financial professional.
- Teacher.
- Legal professional.

The career objective is converted into a standardized
career code and transmitted to the recommendation engine.

## Geographic Preferences

The questionnaire asks students to select their preferred
city and indicate whether they are willing to study in
another city.

Available mobility options:

- Yes.
- No.
- Not sure.

When relocation is accepted, the student can select
additional study destinations.

These preferences are used to identify geographically
suitable academic programs.

## Institution Preferences

Students can choose between:

- Public institutions.
- Private institutions.
- Both public and private institutions.

The selected preference is used by the recommendation
engine to filter higher education opportunities.

## Annual Tuition Budget

Students select their maximum annual tuition budget
in Moroccan dirhams (MAD).

The budget applies to annual tuition fees only.

It does not include:

- Accommodation.
- Transportation.
- Registration fees.
- Other living expenses.

A budget of 0 MAD is a valid preference.

The recommendation engine uses this information to
evaluate the affordability of academic programs.

## Questionnaire Interface

The web questionnaire provides:

- English-language questions.
- Predefined answer choices.
- Numeric input fields for examination grades.
- Automatic subject coefficients.
- Dynamic follow-up questions.
- Saved answers.
- Answer correction controls.
- Profile confirmation.
- Automatic navigation to the Student Profile page
  after confirmation.

## Answer Review and Correction

All submitted answers are available in the Saved Answers
section.

To modify an answer:

1. Open the Questionnaire page.
2. Select Reopen for Corrections if the session is
   already confirmed.
3. Find the relevant answer under Saved Answers.
4. Select Correct.
5. Modify the answer.
6. Save the correction.
7. Complete any new dependent questions.
8. Confirm the updated profile.

Dependent answers are removed when necessary.

For example:

- Changing the baccalaureate stream updates academic
  questions.
- Changing interests updates dependent interest questions.
- Changing mobility preferences updates additional
  city questions.

## Student Profile

After questionnaire confirmation, the application
automatically displays the Student Profile page.

The profile presents answers in organized sections:

- Baccalaureate information.
- Regional examination subjects.
- National examination subjects.
- Interests, skills and career objective.
- Study preferences.

The Student Profile page is read-only.

Students must return to the questionnaire to modify
their answers.

## Profile Data Structure

The questionnaire generates a structured profile
containing the following fields:

| Field | Description |
|---|---|
| `bac` | Baccalaureate stream |
| `code_bac` | Standardized baccalaureate code |
| `examen_national` | National examination grade |
| `examen_regional` | Regional examination grade |
| `notes` | Individual subject grades |
| `exam_results` | Examination grades and coefficients |
| `coefficients_auto` | Automatic coefficient mode |
| `ville_souhaitee` | Preferred city |
| `mobilite` | Relocation preference |
| `autres_villes` | Additional preferred cities |
| `interets` | Academic interests |
| `precision_interets` | Additional interest information |
| `categories_interets` | Standardized interest codes |
| `competences_declarees` | Declared skills |
| `categories_competences` | Standardized skill codes |
| `objectif` | Professional objective |
| `code_metier` | Standardized career code |
| `type_etablissement` | Institution preference |
| `budget_annuel_max` | Maximum annual tuition budget |
| `confirme` | Profile confirmation status |

Internal field names are preserved in French to maintain
compatibility with existing backend and recommendation
modules.

The web interface displays them in English.

## Example Student Profile

```json
{
  "bac": "Sciences mathématiques A",
  "code_bac": "sciences_mathematiques_a",
  "examen_national": 16.08,
  "examen_regional": 16.60,
  "notes": {
    "mathematiques": 17,
    "physique_chimie": 16,
    "sciences_vie_terre": 15,
    "philosophie": 12
  },
  "exam_results": {
    "national:mathematiques": {
      "grade": 17,
      "coefficient": 9
    },
    "national:physique_chimie": {
      "grade": 16,
      "coefficient": 7
    }
  },
  "coefficients_auto": true,
  "ville_souhaitee": "Marrakech",
  "mobilite": "oui",
  "autres_villes": "Casablanca, Rabat",
  "categories_interets": [
    "informatique",
    "data_ia"
  ],
  "categories_competences": [
    "programmation",
    "analyse"
  ],
  "code_metier": "analyste_donnees",
  "type_etablissement": "public",
  "budget_annuel_max": 0,
  "confirme": true
}
```

This is an illustrative profile containing fictitious
student information.

## Questionnaire Session Management

The questionnaire module provides a synchronous
integration function:

```python
from ai.chatbot.questionnaire import traiter_questionnaire
```

### Available Actions

| Action | Description |
|---|---|
| `start` | Initializes a new questionnaire |
| `answer` | Submits an answer to the current question |
| `correct` | Modifies an existing answer |
| `confirm` | Confirms the completed questionnaire |
| `reopen` | Reopens a confirmed questionnaire for correction |

### Session Status

| Status | Description |
|---|---|
| `in_progress` | Questionnaire is being completed or corrected |
| `completed` | Questionnaire has been confirmed |

A completed questionnaire must be reopened before its
answers can be modified.

## Integration Example

Run Python from the repository root.

```python
from ai.chatbot.questionnaire import traiter_questionnaire

options = {
    "inclure_budget_type": True,
    "inclure_examens": True,
    "epreuves_par_filiere": True,
    "coefficients_auto": True,
}

result = traiter_questionnaire(
    None,
    "start",
    **options,
)

state = result["etat"]

result = traiter_questionnaire(
    state,
    "answer",
    {
        "question_code": "bac",
        "answer_text": "Sciences mathématiques A"
    },
    **options,
)

print(result["next_question"])
```

The same configuration options must be maintained
throughout the session.

The questionnaire adapter does not directly manage
database persistence.

## Response Structure

The synchronous adapter returns:

| Field | Description |
|---|---|
| `etat` | Updated questionnaire state |
| `next_question` | Next applicable question |
| `answers_to_save` | Answers to persist |
| `answer_codes_to_delete` | Dependent answers to remove |
| `profile` | Structured student profile |
| `profile_confirmed` | Current confirmation status |
| `errors` | Validation errors |

When all applicable questions are answered,
`next_question` becomes `None`.

Explicit confirmation is required before using the
profile for personalized recommendations.

## Backend Integration

The questionnaire is integrated with the FastAPI backend.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/sessions` | Create a questionnaire session |
| GET | `/sessions` | List student sessions |
| GET | `/sessions/{session_id}` | Retrieve session information |
| POST | `/sessions/{session_id}/actions` | Submit questionnaire actions |
| GET | `/sessions/{session_id}/state` | Retrieve questionnaire state |
| GET | `/sessions/{session_id}/answers` | Retrieve saved answers |

The backend handles:

- User authentication.
- Session ownership.
- Answer persistence.
- Profile validation.
- Questionnaire confirmation.
- Session state management.

## Recommendation Engine Integration

Once the questionnaire is confirmed, the structured
student profile is passed to the P5 recommendation engine.

The recommendation engine uses:

- Baccalaureate stream.
- National and regional grades.
- Individual subject grades.
- Academic interests.
- Skills.
- Career objective.
- Preferred cities.
- Mobility preferences.
- Institution preferences.
- Annual tuition budget.

The engine generates suitable academic recommendations
from the P4 catalogue.

## AI-Assisted Classification

The questionnaire supports optional Gemini integration
for interpreting and classifying student information.

Gemini modules can assist with:

- Interest classification.
- Skill classification.
- Career objective classification.
- Mobility interpretation.

The extracted information is mapped to standardized
catalogue vocabulary.

The structured questionnaire remains usable without
Gemini when students select standardized answer choices.

## Catalogue Vocabulary

The questionnaire uses standardized categories from
the P4 academic catalogue.

Main vocabulary file:

```text
Pathfinder_P4_Livraison/Pathfinder_P4/data/vocabulary.json
```

The vocabulary ensures consistency between:

- P2 — Questionnaire.
- P3 — Backend.
- P4 — Academic Catalogue.
- P5 — Recommendation Engine.

## Terminal Usage

The original terminal questionnaire remains available
for development and testing.

From the repository root:

```powershell
python ai/chatbot/chatbot.py
```

The terminal version is a development tool and does not
provide the complete web application experience.

Optional external vocabulary:

```powershell
python ai/chatbot/chatbot.py --vocabulaire "path/to/vocabulary.json"
```

A confirmed terminal questionnaire is saved locally in
`profil_test.json`.

This file is excluded from Git to avoid publishing
student test data.

## Testing

Run all questionnaire tests from the repository root:

```powershell
python -B -m unittest discover -s ai/chatbot -p "test*.py" -v
```

The tests cover:

- Questionnaire initialization.
- Question sequencing.
- Baccalaureate recognition.
- Dynamic academic questions.
- Grade validation.
- Automatic examination coefficients.
- Budget validation.
- Institution preferences.
- Interest classification.
- Skill classification.
- Career objective classification.
- Mobility preferences.
- Answer correction.
- Profile confirmation.
- Session reopening.
- Invalid input handling.

Use fictitious student information when running tests.

## Limitations

The questionnaire is an academic orientation tool.

Examination subjects, coefficients and admission
requirements may change according to Moroccan education
regulations.

Academic reference data should be periodically reviewed
and updated.

The questionnaire provides information for personalized
recommendations but does not guarantee admission to
any higher education institution.

---

**PathFinder AI — Helping students find their path.**

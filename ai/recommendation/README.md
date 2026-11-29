# PathFinder AI — Recommendation Engine

## Overview

The PathFinder AI recommendation engine (P5) helps Moroccan
students identify suitable higher education programs after
obtaining their baccalaureate.

It analyzes the student's confirmed questionnaire profile,
filters incompatible programs, calculates compatibility
scores, and generates personalized explanations.

The compatibility score is not an admission probability.

## Main Features

- Personalized academic recommendations.
- Baccalaureate stream compatibility.
- National and regional examination analysis.
- Subject grade analysis.
- Interest and skill matching.
- Career goal matching.
- Geographic filtering.
- Public and private institution filtering.
- Annual tuition budget verification.
- Admission requirement verification.
- Explainable recommendation scores.
- Integration with the P4 academic catalogue.

## Module Structure

| File | Description |
|---|---|
| `adapters.py` | Converts questionnaire and catalogue data |
| `constraints.py` | Checks eligibility and feasibility |
| `scoring.py` | Calculates compatibility scores |
| `ranking.py` | Ranks programs by compatibility |
| `explanations.py` | Generates personalized explanations |
| `engine.py` | Executes the recommendation process |
| `demo_catalogue.py` | Demonstrates catalogue integration |
| `test_*.py` | Contains automated unit and regression tests |

## Recommendation Workflow

```mermaid
flowchart TD
    A[Confirmed questionnaire] --> B[Student profile adaptation]
    B --> C[Load P4 academic catalogue]
    C --> D[Filter incompatible programs]
    D --> E[Calculate compatibility scores]
    E --> F[Rank compatible programs]
    F --> G[Generate explanations]
    G --> H[Academic recommendations]
```

## Student Profile

The recommendation engine uses the confirmed questionnaire
profile as its primary input.

| Questionnaire Field | Recommendation Engine Field |
|---|---|
| `code_bac` | `bac_type` |
| `bac` | `bac_text` |
| `ville_souhaitee` | `preferred_city` |
| `mobilite` | `can_relocate` |
| `autres_villes` | `other_cities_text` |
| `notes` | `grades` |
| `examen_national` | `grades.examen_national` |
| `examen_regional` | `grades.examen_regional` |
| `budget_annuel_max` | `max_annual_budget` |
| `type_etablissement` | `preferred_type` |
| `categories_interets` | `interests` |
| `categories_competences` | `skills` |
| `code_metier` | `career_goal` |
| `confirme` | `profile_confirmed` |

Mobility values are converted as follows:

- Yes: `True`
- No: `False`
- Not sure: `None`

Free-text answers are preserved separately from standardized
codes.

## Academic Analysis

The engine considers:

- Moroccan baccalaureate stream.
- National examination grade.
- Regional examination grade.
- Individual subject grades.
- Accepted baccalaureate streams.
- Published minimum grade requirements.
- Available admission and preselection thresholds.

The questionnaire automatically identifies the relevant
national and regional examination subjects and their
coefficients according to the selected baccalaureate stream.

For programs using the national and regional preselection
formula, the engine calculates:

```text
Preselection score =
    75% × National examination grade
  + 25% × Regional examination grade
```

This formula is used to evaluate applicable reference
thresholds.

Admission criteria may vary depending on the institution,
baccalaureate stream and academic year.

Meeting a reference threshold does not guarantee admission.

## Eligibility and Feasibility Constraints

Before calculating compatibility scores, the application's
recommendation pipeline filters programs according to the
student's academic profile and study preferences.

### Academic Eligibility

Programs are excluded when:

- The baccalaureate stream is explicitly incompatible.
- A documented minimum subject grade is not satisfied.
- A known preselection threshold is not satisfied.
- The program is not accessible directly after the
  baccalaureate.

### Interest Matching

Programs must match the student's declared academic
interests.

Related fields, such as Computer Science and Data and
Artificial Intelligence, may also be considered.

The professional objective contributes to the compatibility
score. A different career objective does not automatically
exclude a program matching the student's interests.

### Geographic Constraints

Recommendations consider the student's preferred city
and willingness to relocate.

- No relocation: only programs in the preferred city.
- Relocation accepted: programs in the preferred city and
  additional selected cities when provided.
- Relocation uncertain: compatible programs outside the
  preferred city may be displayed with a warning.

City names are normalized to avoid inconsistencies such as
Casa and Casablanca.

### Institution Preferences

The student may choose:

- Public institutions.
- Private institutions.
- Both public and private institutions.

The recommendation engine respects the selected institution
preference. Selecting both removes the sector restriction.

### Budget Constraints

The annual tuition budget is expressed in Moroccan dirhams
(MAD).

Programs exceeding the student's known budget are excluded.

When a tuition range is available, its upper bound is used
to evaluate affordability.

Private programs with unknown tuition fees may appear as
conditional options when the student has a positive budget.

Unknown costs are not considered verified affordability.

The budget covers annual tuition only and does not include
accommodation, transportation or other expenses.

A zero budget is a valid value. `None` represents an
unknown budget.

## Compatibility Scoring

The recommendation engine uses a weighted scoring system
with a maximum of 100 points.

| Criterion | Weight | Maximum Score |
|---|---:|---:|
| Academic interests | 30% | 30 |
| Academic performance | 25% | 25 |
| Skills | 20% | 20 |
| Career objective | 15% | 15 |
| Institution preference | 10% | 10 |
| **Total** | **100%** | **100** |

The compatibility score is calculated as follows:

```text
Compatibility Score =
    0.30 × Interest Score
  + 0.25 × Academic Score
  + 0.20 × Skill Score
  + 0.15 × Career Goal Score
  + 0.10 × Institution Preference Score
```

Each component is normalized before weighting.

The academic component considers the available grades of
subjects relevant to the program.

The weights remain fixed. Missing information does not
generate additional points.

Programs with a zero or undefined compatibility score are
excluded from recommendations.

## Ranking

Matching programs are ranked according to:

1. Academic eligibility.
2. Practical feasibility.
3. Overall compatibility score.

The backend evaluates the complete available catalogue
before limiting the number of returned recommendations.

This prevents relevant programs from being omitted because
of catalogue pagination.

## Supported Institutions

Depending on the available P4 catalogue data, the engine
can recommend programs and application pathways from:

- National Schools of Applied Sciences (ENSA).
- National Schools of Arts and Crafts (ENSAM).
- National Schools of Commerce and Management (ENCG).
- Preparatory Classes for Grandes Écoles (CPGE).
- Faculties of Sciences and Technology (FST).
- Higher Schools of Technology (EST).
- Faculties of Medicine and Pharmacy.
- Faculties of Sciences.
- Faculties of Economics and Management.
- Faculties of Law.
- Faculties of Letters and Humanities.
- Public universities.
- Private universities.
- Other specialized higher education institutions.

The institution list depends on the programs available in
the catalogue.

## Explainable Recommendations

Each recommendation provides:

- Institution name.
- Program name.
- Compatibility score.
- Reasons why the program matches the student's profile.
- Relevant academic and practical constraints.
- Admission verification notices when necessary.

Explanations may include:

- Matching academic interests.
- Relevant subject grades.
- Matching skills.
- Career objective alignment.
- Geographic compatibility.
- Institution preference compatibility.
- Budget compatibility.
- Preselection score and reference threshold.

## Recommendation Interface

Each recommendation card displays:

- Compatibility percentage.
- Institution name.
- Academic program.
- Why this matches your profile.
- Inspect Card & Official Source button.

The detailed program card provides available information
about:

- Institution.
- City.
- Field of study.
- Degree and academic cycle.
- Program duration.
- Annual tuition fees.
- Admission requirements.
- Eligibility status.
- Career opportunities.
- Official sources.

Students can select programs using the Add to Comparison
button available inside the detailed program card.

## Integration with Other Features

### Compare

Students can compare their selected recommendations in a
structured comparison table.

The comparison includes available information about
institutions, programs, locations, tuition, duration,
admission requirements and compatibility.

### Pathways

The application generates academic pathway diagrams based
on selected recommendations and the student's career
objective.

### Evidence Search

Students can search the academic catalogue and available
documentary sources to verify information about institutions,
programs and admission requirements.

## Usage

Run Python from the repository root.

```python
from ai.recommendation.adapters import (
    adapt_student_profile,
    adapt_p4_program,
)

from ai.recommendation.engine import recommend

student = adapt_student_profile(profile)

institutions_by_id = {
    item["institution_id"]: item
    for item in institutions
}

programs = [
    adapt_p4_program(
        program,
        institutions_by_id[program["institution_id"]],
    )
    for program in exploration_programs
]

results = recommend(
    student,
    programs,
    top_n=max(1, len(programs)),
    verified_only=True,
    include_unverified=True,
)
```

`profile` represents the confirmed questionnaire profile.

`exploration_programs` and `institutions` represent the
academic data loaded from the P4 catalogue.

The backend validates the profile before calling the
recommendation engine.

## Recommendation Modes

The `recommend()` function supports three modes.

| Mode | Configuration |
|---|---|
| General ranking | `verified_only=False` |
| Verified requirements | `verified_only=True, include_unverified=False` |
| Conditional academic recommendations | `verified_only=True, include_unverified=True` |

The web application uses the conditional academic
recommendation mode.

This mode retains relevant programs with incomplete
admission information while clearly indicating which
requirements still need to be verified.

Known incompatible programs remain excluded.

## Recommendation Output

Each recommendation contains:

```json
{
  "program_id": "P-EXAMPLE",
  "program_code": "P-EXAMPLE",
  "program": "Computer Science",
  "score": 85.0,
  "explanations": [],
  "constraints": {
    "eligibility": "eligible",
    "feasibility": "feasible",
    "reasons": []
  }
}
```

The example score is illustrative.

### Eligibility Status

- `eligible`
- `ineligible`
- `unknown`

### Feasibility Status

- `feasible`
- `not_feasible`
- `unknown`

Programs with known incompatibilities are excluded.

Programs with incomplete information may be displayed
with verification notices.

## Grouped Recommendations

The legacy `recommend_grouped()` function remains
available.

```python
from ai.recommendation.engine import recommend_grouped

results = recommend_grouped(
    student,
    programs,
    top_n=5,
)
```

It returns:

```json
{
  "recommendations": [],
  "location_to_verify": []
}
```

When relocation is refused, programs with unknown
locations are separated from programs with compatible
locations.

The `top_n` limit applies independently to each list.

## Backend Integration

The recommendation engine is integrated with the FastAPI
backend through the following endpoint:

```http
GET /sessions/{session_id}/recommendations
```

Optional query parameter:

```text
top_n
```

The endpoint:

1. Verifies the authenticated user and session ownership.
2. Checks that the questionnaire is completed and confirmed.
3. Validates the saved student profile.
4. Loads the complete academic catalogue.
5. Adapts student and program data.
6. Filters and ranks compatible programs.
7. Enriches recommendations with catalogue information.
8. Returns the results to the frontend.

## P4 Academic Catalogue

Catalogue directory:

```text
Pathfinder_P4_Livraison/Pathfinder_P4/data/
```

Main files:

- `programs_exploration.json`
- `institutions.json`
- `vocabulary.json`

P4 identifiers are preserved as strings.

The catalogue provides academic programs, institutions,
locations, interests, skills, career opportunities,
admission information and official references.

Editorial associations and incomplete admission information
must be verified using official institutional sources.

## Testing

Run the recommendation engine tests from the repository
root:

```powershell
python -m unittest discover -s ai/recommendation -p "test_*.py" -v
```

Run the catalogue demonstration:

```powershell
python -m ai.recommendation.demo_catalogue
```

The tests cover:

- Compatibility score calculation.
- Academic eligibility.
- Baccalaureate compatibility.
- Geographic filtering.
- Public and private institution filtering.
- Budget constraints.
- Missing data handling.
- Admission and preselection thresholds.
- Interest and career goal matching.
- Recommendation ranking.
- Explanation generation.
- Regression scenarios.

The catalogue demonstration requires the P4 data files
to be available locally.

## Error Handling

The `top_n` parameter must be an integer greater than
or equal to 1.

Invalid values raise `TypeError` or `ValueError`.

The recommendation engine does not directly return
HTTP status codes.

Input validation and HTTP error handling are managed
by the FastAPI backend.

## Limitations

PathFinder AI is an academic orientation and
decision-support system.

It does not guarantee admission to any institution.

Admission thresholds, competitive examinations, tuition
fees and program availability may change each academic
year.

Students must consult official institutional sources
before submitting their applications.

---

**PathFinder AI — Helping students find their path.**

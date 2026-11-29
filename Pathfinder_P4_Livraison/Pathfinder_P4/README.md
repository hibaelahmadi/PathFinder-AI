# PathFinder AI — Academic Database, Data Engineering & RAG

## Overview

The P4 module provides the academic data infrastructure
for PathFinder AI, an intelligent orientation platform
designed to help Moroccan students explore higher education
opportunities after the baccalaureate.

It provides a structured academic catalogue, institutional
data, admission requirements, official sources, relational
database exports and an evidence retrieval system.

The module supports the questionnaire, backend,
recommendation engine and web application.

## Current Academic Catalogue

The updated runtime catalogue contains:

| Resource | Total |
|---|---:|
| Institutions | 640 |
| Academic program records | 1,918 |
| Post-baccalaureate exploration programs | 306 |
| Institutions represented in exploration programs | 133 |
| Main catalogue source records | 103 |

These figures include the catalogue extensions and corrections
applied by the runtime loader.

The original delivery statistics remain available in
`manifest.json`.

National coverage is not exhaustive, and current admission
conditions are not guaranteed for every institution.

## Main Features

- Moroccan higher education catalogue.
- Public and private institution data.
- Post-baccalaureate program identification.
- Academic and professional opportunity classification.
- Admission requirement management.
- Tuition fee information.
- Geographic classification.
- Official documentary sources.
- Historical accreditation records.
- Relational database exports.
- Hybrid semantic and keyword search.
- Integration with the recommendation engine.
- Evidence-based academic orientation.

## Supported Institutions

The catalogue covers various Moroccan higher education
institutions, including:

- National Schools of Applied Sciences (ENSA).
- National Schools of Arts and Crafts (ENSAM).
- National Schools of Commerce and Management (ENCG).
- Preparatory Classes for Grandes Écoles (CPGE).
- Faculties of Sciences and Technology (FST).
- Higher Schools of Technology (EST).
- Faculties of Medicine and Pharmacy.
- Faculties of Sciences.
- Faculties of Economics and Management.
- Faculties of Law and Political Sciences.
- Faculties of Letters and Humanities.
- Public universities.
- Private universities.
- Vocational training institutions.
- Specialized higher education institutions.

## Module Structure

```text
Pathfinder_P4/
├── data/
├── documents/
├── index/
├── sql/
├── src/
│   └── pathfinder_p4/
│       ├── api.py
│       ├── catalog.py
│       ├── cli.py
│       ├── database.py
│       ├── ingest.py
│       ├── pipeline.py
│       ├── public_routes.py
│       └── retrieval.py
├── docs/
├── tests/
├── Pathfinder_P4_Catalogue.xlsx
├── pathfinder.sqlite
├── manifest.json
├── requirements.txt
├── requirements-tested.txt
├── pyproject.toml
└── README.md
```

## Main Resources

| Resource | Description |
|---|---|
| `data/programs.json` | Complete documentary academic catalogue |
| `data/programs_exploration.json` | Post-baccalaureate exploration catalogue |
| `data/institutions.json` | Higher education institutions |
| `data/admission_updates.json` | Admission and tuition information updates |
| `data/admissions.json` | Admission records |
| `data/sources.json` | Documentary sources and references |
| `data/careers.json` | Career opportunities |
| `data/program_careers.json` | Program-to-career relationships |
| `data/pathways.json` | Academic pathways |
| `data/vocabulary.json` | Standardized academic vocabulary |
| `data/accreditation_history.json` | Historical accreditation records |
| `data/coverage_remaining.json` | Remaining catalogue coverage gaps |
| `data/quality_issues.json` | Identified data quality issues |
| `data/taxonomy_rules.json` | Academic classification rules |
| `documents/chunks.jsonl` | Structured documentary evidence |
| `index/` | Search and vector index |
| `pathfinder.sqlite` | Local relational database |
| `sql/postgresql_import.sql` | PostgreSQL import script |
| `Pathfinder_P4_Catalogue.xlsx` | Human-readable catalogue export |
| `manifest.json` | Original delivery statistics and scope |

## Database Architecture

```mermaid
flowchart TD
    A[Institutional and official sources] --> B[Structured JSON catalogue]
    B --> C[Data validation and enrichment]
    C --> D[Relational database exports]
    C --> E[Documentary corpus]
    E --> F[Hybrid search index]
    C --> G[Academic catalogue API]
    F --> G
    G --> H[PathFinder AI application]
```

The JSON catalogue and its runtime extensions provide
the reference data used by the application.

SQLite, CSV and Excel files are derived exports.
They may reflect an earlier catalogue snapshot until
they are regenerated.

## Academic Program Data

Each academic program may contain:

- Unique program identifier.
- Institution identifier.
- Program name.
- Field of study.
- Degree type.
- Academic cycle.
- Program duration.
- Entry route.
- Accepted baccalaureate streams.
- Required academic subjects.
- Admission requirements.
- Reference preselection thresholds.
- Annual tuition fees.
- Academic interests.
- Relevant skills.
- Career opportunities.
- Official sources.
- Academic year.
- Verification status.

Missing information is represented explicitly.

## Catalogue Enrichment

The updated catalogue includes additional academic
pathways and institutional information.

The enrichment process improves:

- ENSA preparatory and engineering pathways.
- ENSAM engineering pathways.
- Public CPGE programs.
- ENCG programs.
- Medicine and pharmacy programs.
- Scientific university programs.
- Economics and management programs.
- Law and political sciences programs.
- Literature and humanities programs.
- Private institution programs.
- Admission conditions.
- Tuition information.
- Campus identification.
- Program interest classification.

The `catalog.py` module applies admission updates and
classification corrections.

The `public_routes.py` module provides additional
documented public academic pathways.

These extensions are applied when loading the catalogue.

## Public and Private Institutions

Institutions are classified according to their sector.

The catalogue supports:

- Public institutions.
- Private institutions.
- Institutions with special legal or organizational status.

Sector information is used by the recommendation engine
to respect the student's institution preferences.

Uncertain classifications must not be presented as
verified public or private status.

## Geographic Information

Institution records include available geographic information:

- City.
- Campus location.
- Institutional affiliation.
- Location verification status.

Campus locations are distinguished from administrative
addresses and institutional networks.

This information supports recommendations based on:

- Preferred city.
- Additional selected cities.
- Willingness to relocate.

A registered institutional address does not necessarily
confirm the exact teaching campus.

## Admission Requirements

Where available, the catalogue includes:

- Accepted baccalaureate streams.
- Minimum subject grades.
- Preselection thresholds.
- Admission examinations.
- Academic year.
- Application requirements.
- Direct or indirect post-baccalaureate access.

Some competitive institutions use reference preselection
formulas based on national and regional examination grades:

```text
Preselection score =
    75% × National examination grade
  + 25% × Regional examination grade
```

The recommendation engine uses this formula when
evaluating applicable reference thresholds.

Historical thresholds must not be interpreted as
guaranteed admission requirements for future campaigns.

## Academic Entry Routes

The catalogue distinguishes between:

- Direct post-baccalaureate programs.
- Integrated preparatory cycles.
- Competitive preparatory classes.
- Bachelor's degree pathways.
- Engineering cycles requiring prior higher education.
- Master's degree programs.
- Historical or archived programs.

For example, an engineering specialization accessible
after two preparatory years must not be represented
as direct entry into the engineering cycle.

Instead, the corresponding post-baccalaureate pathway
should be documented.

## Tuition Fees

The `annual_cost` field represents annual tuition fees
in Moroccan dirhams (MAD).

It excludes:

- Registration fees.
- Accommodation.
- Transportation.
- Supplies.
- Other living expenses.

| Value | Meaning |
|---|---|
| `0` | Documented tuition-free program |
| Positive number | Available annual tuition amount |
| `null` | Unknown or unverified tuition |

Tuition ranges may also be provided when exact fees
are unavailable.

Unknown tuition must not be interpreted as free education.

## Standardized Vocabulary

The catalogue provides a shared academic vocabulary
through:

```text
data/vocabulary.json
```

The vocabulary includes standardized categories for:

- Baccalaureate streams.
- Academic subjects.
- Academic interests.
- Student skills.
- Career paths.

These codes ensure compatibility between the
questionnaire, backend and recommendation engine.

Editorial classifications must remain distinguishable
from officially documented admission requirements
and career outcomes.

## Retrieval-Augmented Generation (RAG)

The P4 module provides an evidence retrieval system
that allows students to explore academic information
supported by documentary sources.

The retrieval system combines:

- TF-IDF lexical search.
- Latent Semantic Analysis (LSA).
- Vector similarity.
- Catalogue keyword matching.
- Metadata filtering.
- Source-aware result ranking.

The documentary hybrid score combines:

```text
Retrieval Score =
    0.70 × Lexical Similarity
  + 0.30 × Semantic Similarity
```

Updated catalogue summaries are combined with indexed
documentary evidence.

Retrieval scores represent search relevance, not
academic compatibility or admission probability.

## Evidence Search

The Evidence Search feature allows students to search
for information about:

- Universities and schools.
- Academic programs.
- Admission requirements.
- Tuition fees.
- Baccalaureate eligibility.
- Engineering pathways.
- Career opportunities.
- Official institutional references.

Example queries:

```text
ENSA Marrakech admission requirements
Medicine faculties in Morocco
Computer Science programs in Rabat
CPGE admission requirements
Private universities with AI programs
ENCG tuition fees
```

Each result may include:

- Documentary information.
- Institution and program references.
- Source title.
- Source publisher.
- Official or documentary URL.
- Academic year.
- Verification status.
- Retrieval relevance score.

The retrieval module does not generate unsupported
admission claims.

## Evidence Retrieval API

The asynchronous evidence retrieval function is:

```python
from pathfinder_p4.retrieval import retrieve_evidence
```

Example:

```python
import asyncio

from pathfinder_p4.retrieval import retrieve_evidence


async def main():
    evidence = await retrieve_evidence(
        query="ENSA Marrakech admission requirements",
        filters={},
        top_k=5,
    )

    for result in evidence:
        print(result)


asyncio.run(main())
```

The `top_k` parameter must be between 1 and 50.

The retrieval system can operate locally without an
external AI API key.

## Standalone P4 API

The module provides a FastAPI application for
independent development and testing.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Service health check |
| GET | `/api/v1/programs` | Browse academic programs |
| GET | `/api/v1/programs/{program_id}` | Retrieve program details |
| GET | `/api/v1/institutions` | Retrieve institutions |
| GET | `/api/v1/careers` | Retrieve careers |
| GET | `/api/v1/pathways` | Retrieve academic pathways |
| POST | `/api/v1/compare` | Compare academic programs |
| POST | `/api/v1/evidence` | Search documentary evidence |

The program endpoint supports filtering by:

- City.
- Institution sector.
- Academic field.
- Direct post-baccalaureate access.
- Historical catalogue inclusion.

Pagination is supported through `offset` and `limit`.

## Main Application Backend Integration

The main PathFinder AI FastAPI backend exposes
catalogue information through:

| Method | Endpoint |
|---|---|
| GET | `/catalogue/programs` |
| GET | `/catalogue/programs/{program_id}` |
| GET | `/catalogue/{resource}` |
| GET | `/catalogue/vocabulary/current` |
| POST | `/catalogue/evidence` |

The main backend manages application-level authentication,
student sessions and academic recommendation integration.

## Recommendation Engine Integration

The P5 recommendation engine loads the updated
exploration catalogue using:

```python
from pathfinder_p4.catalog import load

programs = load("programs_exploration")
institutions = load("institutions")
```

The runtime loader applies the latest catalogue extensions
and admission updates.

The recommendation engine evaluates the complete
available exploration catalogue using:

- Baccalaureate compatibility.
- National and regional examination grades.
- Subject grades.
- Academic interests.
- Student skills.
- Career objective.
- Geographic preferences.
- Institution sector.
- Annual tuition budget.
- Available admission requirements.

The academic catalogue does not contain precomputed
personalized compatibility scores.

These scores are calculated dynamically by P5.

## Program Cards

The catalogue exposes detailed program information
through:

```python
from pathfinder_p4.catalog import card

program_details = card(program_id)
```

Program cards provide available academic information,
institution details, documentary references and
verification warnings.

They are used by the application's
Inspect Card & Official Source feature.

## Program Comparison

The P4 module provides a comparison function:

```python
from pathfinder_p4.catalog import compare

results = compare([
    program_id_1,
    program_id_2
])
```

The standalone comparison function accepts between
1 and 10 program identifiers.

The PathFinder AI web application allows students to
compare up to four selected recommendations.

The comparison table uses available information such as:

- Institution.
- Program.
- City.
- Institution sector.
- Degree.
- Duration.
- Annual tuition.
- Admission requirements.
- Official references.

## Academic Pathways

The catalogue contains academic pathway information
connecting educational programs and career opportunities.

The web application uses catalogue information and
selected recommendations to display academic pathway
diagrams.

For example:

```mermaid
flowchart TD
    A[Baccalaureate] --> B[ENSA preparatory cycle]
    A --> C[CPGE]
    A --> D[Computer Science degree]
    B --> E[Engineering cycle]
    C --> E
    D --> F[Master's degree]
    E --> G[Computer Science career]
    F --> G
```

Pathways are illustrative academic routes and do not
guarantee progression or admission.

## Database Exports

### SQLite

The local SQLite database is available at:

```text
pathfinder.sqlite
```

It provides relational access to the academic
catalogue snapshot.

### PostgreSQL

The PostgreSQL import script is available at:

```text
sql/postgresql_import.sql
```

The script provides an initial import into a dedicated
P4 database schema.

It is separate from the main application's database
migrations and must not be used as a replacement
for them.

### CSV and Excel

The catalogue also provides CSV and Excel exports
for analysis, inspection and data quality review.

Manual modifications to Excel files do not automatically
update the JSON catalogue or relational databases.

## Installation

Python 3.11 or later is required.

Navigate to the P4 module:

```bash
cd Pathfinder_P4_Livraison/Pathfinder_P4
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment.

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

Keep the original directory structure because the
editable package loads catalogue data from the
module directories.

## Running the Standalone API

Start the P4 FastAPI server:

```bash
python -m uvicorn pathfinder_p4.api:app --host 127.0.0.1 --port 8000
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

This standalone server is intended for independent
P4 development and testing.

## Command-Line Search

Run an evidence search directly from the terminal:

```bash
python -m pathfinder_p4.cli search "ENSA Marrakech"
```

No external AI API key is required for local retrieval.

## Updating the Catalogue

Update the canonical JSON data and applicable catalogue
extension modules.

After reviewing the modifications, run:

```bash
python -m pathfinder_p4.pipeline
```

The pipeline performs:

1. Catalogue validation.
2. Identifier and relationship validation.
3. Vocabulary validation.
4. Relational database export.
5. Documentary corpus reconstruction.
6. Vector index rebuilding.

The index verifies its consistency with the
documentary corpus.

An outdated or inconsistent index must be rebuilt
before it can be used reliably.

## Testing

Run the P4 tests from the `Pathfinder_P4` directory:

```bash
python -m unittest discover -s tests -v
```

The tests cover catalogue integrity, source references,
data consistency, database functions and evidence
retrieval.

## Team Integration

| Module | Responsibilities |
|---|---|
| P1 — Frontend | Display catalogue information, program cards, comparisons and evidence |
| P2 — Questionnaire | Collect student information using standardized vocabulary |
| P3 — Backend | Manage API integration, authentication and persistence |
| P4 — Database and RAG | Maintain academic data, sources and evidence retrieval |
| P5 — Recommendation Engine | Filter and rank academic programs using confirmed student profiles |

## Technologies

- Python.
- JSON.
- CSV.
- SQLite.
- PostgreSQL.
- FastAPI.
- Pydantic.
- NumPy.
- SciPy.
- Scikit-learn.
- TF-IDF.
- Latent Semantic Analysis.
- Vector similarity.
- PyMuPDF.

## Data Quality and Verification Rules

The following rules must be respected:

1. Unknown data must remain explicitly identified.
2. Missing tuition information must never be interpreted
   as free tuition.
3. Accreditation does not guarantee current admission.
4. Historical programs must not automatically be presented
   as currently available.
5. Engineering cycles must not be confused with direct
   post-baccalaureate entry routes.
6. Institutional addresses must not automatically be
   interpreted as verified teaching campuses.
7. Source consultation dates must not be confused with
   admission campaign dates.
8. Reference thresholds must not be presented as guaranteed
   admission conditions.
9. Editorial interest and career associations must remain
   distinguishable from official institutional information.
10. Official sources must remain accessible whenever
    available.

## Limitations

The academic catalogue does not guarantee exhaustive
coverage of every Moroccan higher education institution.

Admission requirements, tuition fees, accreditation
status and program availability may change.

Some catalogue records contain historical, editorial
or incomplete information.

PathFinder AI is an academic orientation and
decision-support system, not an official admission
platform.

Students must verify current information using
official institutional sources before applying.

---

**PathFinder AI — Helping students find their path.**

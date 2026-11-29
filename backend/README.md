# PathFinder AI — Backend API

## Overview

The PathFinder AI backend provides the application
infrastructure for an intelligent academic orientation
platform designed for Moroccan students.

Built with FastAPI and PostgreSQL, it connects the
frontend, student questionnaire, academic catalogue,
recommendation engine and evidence retrieval system.

The backend manages authentication, data persistence,
questionnaire sessions, academic recommendations and
communication between the different application modules.

## Main Features

- Student registration and authentication.
- JWT-based access tokens.
- Secure password hashing.
- PostgreSQL database integration.
- Database migrations with Alembic.
- Student profile management.
- Interactive questionnaire sessions.
- Answer validation and correction.
- Automatic examination coefficient integration.
- Personalized academic recommendations.
- Academic catalogue access.
- Official documentary sources.
- Evidence retrieval.
- API documentation.
- Deployment configuration.
- Application and database health monitoring.

## Technologies

| Technology | Purpose |
|---|---|
| Python 3.12+ | Backend programming |
| FastAPI | REST API development |
| Uvicorn | ASGI server |
| PostgreSQL | Relational database |
| SQLAlchemy | Object-relational mapping |
| Alembic | Database migrations |
| Psycopg | PostgreSQL connection |
| Pydantic | Data validation |
| JWT | Authentication tokens |
| Argon2 | Password hashing |
| NumPy | Numerical computation |
| SciPy | Evidence retrieval support |
| Pytest | Automated testing |
| Gemini | Optional questionnaire enrichment |

## Project Structure

```text
backend/
├── app/
│   ├── api/
│   │   ├── auth.py
│   │   ├── profiles.py
│   │   ├── sessions.py
│   │   ├── recommendations.py
│   │   ├── catalogue.py
│   │   ├── institutions.py
│   │   ├── campuses.py
│   │   ├── programs.py
│   │   ├── careers.py
│   │   ├── admission_criteria.py
│   │   └── sources.py
│   ├── core/
│   ├── db/
│   ├── models/
│   ├── schemas/
│   └── main.py
├── migrations/
│   └── versions/
├── tests/
├── .env.example
├── alembic.ini
├── openapi.json
├── pyproject.toml
└── README.md
```

## System Architecture

```mermaid
flowchart TD
    A[React Frontend] --> B[FastAPI Backend]
    B --> C[PostgreSQL Database]
    B --> D[P2 Questionnaire]
    B --> E[P5 Recommendation Engine]
    B --> F[P4 Academic Catalogue]
    E --> F
    F --> G[Evidence Retrieval System]
```

The backend acts as the central communication layer
between the application modules.

## Application Workflow

The backend supports the complete student orientation
journey:

1. Student registration or login.
2. Questionnaire session creation.
3. Answer collection and validation.
4. Student profile confirmation.
5. Personalized recommendation generation.
6. Academic program inspection.
7. Program comparison.
8. Academic pathway exploration.
9. Evidence retrieval.

The comparison and pathway interfaces are managed by
the frontend using recommendations and catalogue data.

Evidence Search is also accessible independently from
the guided orientation journey.

## Installation Requirements

Before running the application, install:

- Python 3.12 or later.
- PostgreSQL.
- Git.
- Node.js and npm for the frontend.

Keep the complete repository structure because the
backend imports the questionnaire, recommendation
engine and P4 catalogue from sibling directories.

## Local Installation

Clone the repository:

```bash
git clone https://github.com/hibaelahmadi/PathFinder-AI.git
```

Navigate to the project:

```bash
cd PathFinder-AI
git checkout develop
git pull origin develop
cd backend
```

Create a Python virtual environment:

```bash
python -m venv .venv
```

### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### macOS, Linux or WSL

```bash
source .venv/bin/activate
```

Install the backend dependencies:

```bash
python -m pip install -e .
```

Install development dependencies when needed:

```bash
python -m pip install -e ".[dev]"
```

The editable installation also makes the questionnaire,
recommendation engine and P4 Python package available
to the backend.

## PostgreSQL Database Setup

Create a PostgreSQL login role named:

```text
pathfinder_app
```

Create a database named:

```text
pathfinder_db
```

The database should be owned by `pathfinder_app`.

Each developer can use a local PostgreSQL database
with their own credentials.

The application database stores information such as:

- User accounts.
- Student profiles.
- Questionnaire sessions.
- Questionnaire answers.
- Academic catalogue tables.
- Institutional and program relationships.
- Admission criteria and sources.

The P4 runtime catalogue is loaded separately from
its structured JSON files and catalogue extensions.

Creating the PostgreSQL tables does not automatically
import the complete P4 catalogue into PostgreSQL.

## Environment Configuration

Copy `.env.example` to `.env` inside the backend folder.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

Configure the environment variables:

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=pathfinder_db
DB_USER=pathfinder_app
DB_PASSWORD=your_postgresql_password

JWT_SECRET_KEY=your_generated_secret
ACCESS_TOKEN_EXPIRE_MINUTES=30

CORS_ORIGINS=["http://localhost:5173","http://127.0.0.1:5173"]

QUESTIONNAIRE_ENRICH_PROFILE=false
```

Generate a private JWT signing secret:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Copy the generated value into `JWT_SECRET_KEY`.

The JWT signing secret must contain at least
32 characters.

Never commit the `.env` file, database passwords,
API keys or JWT signing secrets to GitHub.

## Database Migrations

The backend uses Alembic to manage database schemas.

Apply the existing migrations:

```bash
python -m alembic upgrade head
```

Check the current migration:

```bash
python -m alembic current
```

Check consistency between database models and migrations:

```bash
python -m alembic check
```

Current migration head:

```text
c4a812f6d930
```

Run the migrations after pulling changes that modify
the database schema.

## Running the Backend

From the `backend` directory, run:

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

The backend is available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI provides interactive API documentation.

| Resource | URL |
|---|---|
| API | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI specification | http://127.0.0.1:8000/openapi.json |
| Health check | http://127.0.0.1:8000/health |
| Database readiness | http://127.0.0.1:8000/health/ready |

## Authentication API

The backend provides secure account registration
and authentication.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Create a student account |
| POST | `/auth/login` | Authenticate a user |
| GET | `/auth/me` | Retrieve the authenticated user |

### Registration

Example request:

```json
{
  "email": "student@example.com",
  "password": "StudentPassword2026"
}
```

Requirements:

- Valid email address.
- Minimum password length of 8 characters.
- Maximum password length of 128 characters.
- Unique email address.
- Email normalization to lowercase.

Passwords are securely hashed using Argon2.

New accounts receive the student role.

Users cannot assign themselves administrative
privileges during registration.

### Login

The login endpoint returns a JWT access token.

Example response:

```json
{
  "access_token": "example_access_token",
  "token_type": "bearer"
}
```

Protected requests must include:

```http
Authorization: Bearer <access_token>
```

Access tokens expire after the configured lifetime,
which defaults to 30 minutes.

## Student Profile API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/profiles/me` | Retrieve the stored student profile |
| PATCH | `/profiles/me` | Create or partially update the stored profile |

These endpoints remain available for backend compatibility.

However, the current web application's Student Profile
page displays the answers from the latest selected
questionnaire session.

The displayed questionnaire profile is read-only.

Students must return to the questionnaire to modify
their answers.

Questionnaire confirmation does not automatically
synchronize the separate `/profiles/me` database record.

Personalized recommendations use the confirmed
questionnaire session rather than the independent
editable profile.

## Questionnaire Sessions API

The backend integrates the P2 questionnaire module
to manage student orientation sessions.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/sessions` | Create a questionnaire session |
| GET | `/sessions` | List user sessions |
| GET | `/sessions/{session_id}` | Retrieve session information |
| GET | `/sessions/{session_id}/answers` | Retrieve saved answers |
| GET | `/sessions/{session_id}/state` | Retrieve session state |
| POST | `/sessions/{session_id}/actions` | Process questionnaire actions |

All questionnaire session endpoints require authentication.

Users can only access their own sessions.

### Questionnaire Information

The backend collects and stores:

- Baccalaureate stream.
- National examination grade.
- Regional examination grade.
- Individual subject grades.
- Automatic examination coefficients.
- Academic interests.
- Student skills.
- Career objective.
- Preferred city.
- Additional preferred cities.
- Mobility preference.
- Institution preference.
- Annual tuition budget.

Questions about examination subjects adapt to the
selected Moroccan baccalaureate stream.

Decimal grades are supported.

Subject coefficients are assigned automatically
through the questionnaire module.

### Supported Questionnaire Actions

| Action | Description |
|---|---|
| `start` | Initialize a questionnaire |
| `answer` | Submit a new answer |
| `correct` | Correct an existing answer |
| `confirm` | Confirm the questionnaire |
| `reopen` | Reopen a confirmed questionnaire |

Example answer request:

```json
{
  "action": "answer",
  "reponse": {
    "question_code": "bac",
    "answer_text": "Sciences mathématiques A"
  }
}
```

### Session States

```mermaid
stateDiagram-v2
    [*] --> in_progress
    in_progress --> in_progress: Answer or correct
    in_progress --> completed: Confirm
    completed --> in_progress: Reopen
```

A questionnaire must be explicitly confirmed
before personalized recommendations can be generated.

Corrections may remove dependent answers and
require additional questions.

Successful actions persist the answers and session
state in a database transaction.

Session row locks prevent simultaneous actions
from creating inconsistent states.

Invalid actions are rejected without saving
incorrect answers.

## Academic Catalogue API

The backend provides relational database endpoints
for academic information.

| Resource | Endpoint | Optional Filters |
|---|---|---|
| Institutions | `/institutions` | None |
| Campuses | `/campuses` | `institution_id` |
| Programs | `/programs` | `campus_id`, `institution_id`, `field` |
| Careers | `/careers` | `program_id` |
| Admission criteria | `/admission-criteria` | `program_id`, `academic_year`, `campaign`, `verification_status` |
| Sources | `/sources` | `program_id`, `criterion_id` |

Each resource supports listing and retrieval
by its numeric database identifier.

Pagination parameters:

- `offset`: default 0.
- `limit`: default 20, maximum 100.

Multiple filters are combined using logical AND.

Missing records return HTTP 404.

## P4 Academic Catalogue Integration

The backend also exposes the updated P4 structured
academic catalogue independently of the relational
catalogue tables.

The integrated runtime catalogue contains:

| Resource | Total |
|---|---:|
| Academic program records | 1,918 |
| Institutions | 640 |
| Post-baccalaureate exploration programs | 306 |
| Institutions represented in exploration programs | 133 |

These figures reflect the updated runtime catalogue.

### P4 Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/catalogue/programs` | Browse academic programs |
| GET | `/catalogue/programs/{program_id}` | Retrieve a detailed program card |
| GET | `/catalogue/institutions` | Browse institutions |
| GET | `/catalogue/careers` | Browse careers |
| GET | `/catalogue/sources` | Retrieve documentary sources |
| GET | `/catalogue/pathways` | Retrieve academic pathways |
| GET | `/catalogue/vocabulary/current` | Retrieve standardized vocabulary |
| POST | `/catalogue/evidence` | Search academic evidence |

The P4 catalogue supports filtering by:

- City.
- Institution sector.
- Academic field.
- Direct post-baccalaureate access.
- Historical program inclusion.

P4 program identifiers are preserved as strings.

## Recommendation Engine Integration

The backend integrates the P5 recommendation engine
with confirmed student questionnaire profiles.

### Recommendation Endpoint

```http
GET /sessions/{session_id}/recommendations
```

Optional query parameter:

```text
top_n
```

The parameter accepts values between 1 and 2000,
with a default of 2000.

### Recommendation Process

The backend:

1. Verifies the authenticated user.
2. Verifies questionnaire session ownership.
3. Checks that the questionnaire is confirmed.
4. Validates the student's saved profile.
5. Loads the complete P4 exploration catalogue.
6. Adapts student and academic program data.
7. Filters incompatible programs.
8. Calculates compatibility scores.
9. Ranks the remaining programs.
10. Attaches catalogue information and explanations.
11. Returns the personalized recommendations.

The complete available exploration catalogue is
evaluated before applying the result limit.

### Recommendation Criteria

Recommendations consider:

- Baccalaureate compatibility.
- National and regional examination grades.
- Individual subject grades.
- Academic interests.
- Student skills.
- Career objective.
- Preferred study cities.
- Mobility preferences.
- Institution sector.
- Annual tuition budget.
- Available admission requirements.

Known incompatible programs are excluded.

Relevant programs with incomplete admission data
may be returned with verification warnings.

### Compatibility Scoring

| Criterion | Weight |
|---|---:|
| Academic interests | 30% |
| Academic performance | 25% |
| Skills | 20% |
| Career objective | 15% |
| Institution preference | 10% |
| **Total** | **100%** |

The compatibility score is calculated by P5.

It is not a guarantee or probability of admission.

### Recommendation Response

The endpoint returns:

```json
{
  "session_id": 1,
  "recommendations": [],
  "recommendations_total": 0,
  "location_to_verify": [],
  "location_to_verify_total": 0
}
```

Each recommendation includes the program identifier,
compatibility score, explanations, eligibility and
feasibility constraints, and available catalogue data.

The frontend displays these results as personalized
recommendation cards.

## Program Cards and Official Sources

Detailed program information is available through:

```http
GET /catalogue/programs/{program_id}
```

Program cards provide available information about:

- Institution name.
- Academic program.
- City.
- Institution sector.
- Degree and academic cycle.
- Program duration.
- Annual tuition fees.
- Admission conditions.
- Eligibility status.
- Career opportunities.
- Documentary sources.
- Verification warnings.

The frontend uses these cards for the
Inspect Card & Official Source feature.

## Compare Integration

The frontend allows students to select up to
four recommended programs for comparison.

The comparison uses recommendation results and
detailed catalogue information.

The comparison table displays relevant academic
and practical differences between selected programs.

The main backend does not require a separate
comparison endpoint.

## Pathways Integration

The backend provides academic pathway resources
through:

```http
GET /catalogue/pathways
```

The frontend combines catalogue information,
selected recommendations and the student's career
objective to generate academic pathway diagrams.

These diagrams represent possible academic routes
rather than guaranteed progression.

## Evidence Search API

The backend integrates P4's hybrid evidence
retrieval system.

### Endpoint

```http
POST /catalogue/evidence
```

Authentication is required.

Example request:

```json
{
  "query": "ENSA Marrakech admission requirements",
  "filters": {},
  "top_k": 5
}
```

The retrieval system combines:

- Catalogue keyword matching.
- TF-IDF lexical search.
- Latent Semantic Analysis.
- Vector similarity.
- Metadata filtering.

Results include documentary information,
source references and retrieval scores.

Evidence retrieval does not require Gemini
or an external AI API key.

A retrieval score represents information relevance,
not student compatibility or admission probability.

## Optional Gemini Integration

The questionnaire supports optional Gemini-based
profile enrichment.

Gemini can assist with:

- Academic interest classification.
- Skill classification.
- Career objective classification.
- Mobility interpretation.

Install the optional dependencies:

```bash
python -m pip install -e ".[gemini]"
```

Configure Gemini according to the questionnaire
module documentation before enabling enrichment.

The default configuration is:

```dotenv
QUESTIONNAIRE_ENRICH_PROFILE=false
```

Gemini is not required for the standard structured
questionnaire and recommendation workflow.

## Security and Data Protection

The backend implements:

- Argon2 password hashing.
- JWT authentication.
- Token expiration.
- User account validation.
- Owner-protected profiles and sessions.
- Request data validation.
- Database transaction management.
- Restricted browser origins.
- Environment-based secret management.

Sensitive information must never be exposed
through public API responses or committed to GitHub.

## Error Handling

The backend returns appropriate HTTP status codes.

| Status Code | Description |
|---|---|
| 200 | Successful request |
| 201 | Resource successfully created |
| 401 | Authentication required or invalid credentials |
| 404 | Resource not found |
| 409 | Conflicting state or unconfirmed questionnaire |
| 422 | Invalid request data |
| 500 | Internal server error |
| 503 | Database, catalogue or evidence service unavailable |

## Health Monitoring

### Application Health

```http
GET /health
```

Example response:

```json
{
  "status": "ok"
}
```

This endpoint confirms that the FastAPI process
is responding.

### Database Readiness

```http
GET /health/ready
```

Example response:

```json
{
  "status": "ok",
  "database": "ok",
  "migration": "c4a812f6d930"
}
```

The readiness endpoint checks PostgreSQL access
and the applied Alembic migration.

It returns HTTP 503 when the database is
unavailable or its schema is outdated.

## Frontend Integration

The React frontend communicates with the FastAPI
backend through HTTP requests.

For local development, the Vite proxy forwards:

```text
/api/*
```

to:

```text
http://127.0.0.1:8000
```

The proxy removes the `/api` prefix before
forwarding requests to FastAPI.

Start the backend in one terminal.

In a second terminal:

```bash
cd frontend
npm ci
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

Backend URL:

```text
http://127.0.0.1:8000
```

Each developer must run their own local backend
or connect to a deployed shared backend.

## Deployment Configuration

The repository includes configuration for
a potential cloud deployment using:

| Component | Platform |
|---|---|
| Backend | Render |
| PostgreSQL database | Neon |
| Frontend | Cloudflare Pages |
| Source control | GitHub |

The deployment configuration is available in:

```text
render.yaml
```

This configuration prepares the application
for deployment but does not automatically
create a live public service.

### Backend Build Command

```bash
cd backend && python -m pip install -e .
```

### Backend Start Command

```bash
cd backend && python -m alembic upgrade head && exec python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT --workers 1
```

Keep the repository root as Render's root directory
because the backend imports sibling modules.

The deployment requires externally configured
PostgreSQL credentials and a private JWT secret.

### Production Environment Variables

| Variable | Description |
|---|---|
| `DB_HOST` | Hosted PostgreSQL hostname |
| `DB_PORT` | PostgreSQL port |
| `DB_NAME` | Database name |
| `DB_USER` | Database user |
| `DB_PASSWORD` | Private database password |
| `DB_SSLMODE` | Database TLS connection mode |
| `DB_CHANNEL_BINDING` | Optional connection security setting |
| `JWT_SECRET_KEY` | Private token-signing secret |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token lifetime |
| `CORS_ORIGINS` | Authorized frontend origins |
| `QUESTIONNAIRE_ENRICH_PROFILE` | Optional AI enrichment |

Use the actual hosted database connection
settings provided by the database service.

Apply database migrations through a single
migration runner before starting additional
application instances.

### Production Frontend Configuration

The frontend must use the actual deployed API URL:

```dotenv
VITE_API_URL=https://your-api.onrender.com
```

Configure `CORS_ORIGINS` with the actual deployed
frontend origin.

Never include database credentials or JWT signing
secrets in frontend environment variables.

## Testing

Install development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Run the backend tests:

```bash
python -m pytest
```

### PostgreSQL Integration Tests

Create a separate test database named:

```text
pathfinder_test_db
```

Use a separate database for integration tests
to protect application data.

Apply the existing migrations to the test database
before enabling database tests.

Windows PowerShell:

```powershell
$previousDbName = $env:DB_NAME

try {
    $env:DB_NAME = "pathfinder_test_db"
    python -m alembic upgrade head
}
finally {
    if ($null -eq $previousDbName) {
        Remove-Item Env:DB_NAME -ErrorAction SilentlyContinue
    }
    else {
        $env:DB_NAME = $previousDbName
    }
}
```

Run the database integration tests:

```powershell
$env:RUN_DB_TESTS = "1"

try {
    python -m pytest tests/test_catalogue_database.py -v
}
finally {
    Remove-Item Env:RUN_DB_TESTS -ErrorAction SilentlyContinue
}
```

Database integration tests are skipped unless
`RUN_DB_TESTS=1`.

### Questionnaire Tests

From the repository root:

```bash
python -B -m unittest discover -s ai/chatbot -p "test*.py" -v
```

### Recommendation Engine Tests

From the repository root:

```bash
python -m unittest discover -s ai/recommendation -p "test_*.py" -v
```

Use fictitious student information for development
and testing.

## Troubleshooting

| Problem | Possible Solution |
|---|---|
| Backend does not start | Check Python version and installed dependencies |
| Database connection error | Verify PostgreSQL and `.env` credentials |
| Database schema unavailable | Run `python -m alembic upgrade head` |
| Frontend connection refused | Ensure FastAPI is running on port 8000 |
| Authentication error | Check credentials and access token |
| CORS error | Verify the configured frontend origin |
| Recommendations unavailable | Confirm the questionnaire first |
| Empty recommendation list | Review student criteria and catalogue coverage |
| Evidence retrieval unavailable | Check P4 data and search index |

## Team Integration

| Module | Responsibility |
|---|---|
| P1 — Frontend | User interface and student experience |
| P2 — Questionnaire | Student information collection |
| P3 — Backend | API, authentication and persistence |
| P4 — Database and RAG | Academic catalogue and evidence retrieval |
| P5 — Recommendation Engine | Personalized filtering, scoring and ranking |

## Limitations

PathFinder AI is an academic orientation and
decision-support platform.

The backend does not guarantee admission to
higher education institutions.

Admission criteria, tuition fees and program
availability depend on available catalogue data
and may change over time.

Students must verify current information using
official institutional sources.

---

**PathFinder AI — Helping students find their path.**

# PathFinder AI 🎓

**Find your path after the Moroccan Baccalaureate.**

PathFinder AI is an academic and career orientation application for Moroccan students. It helps students explore higher education opportunities based on their academic results, interests, skills, career objectives, preferred cities and annual tuition budget.

## ✨ Features

- Student registration and secure sign-in.
- Adaptive orientation questionnaire with Baccalaureate streams, national and regional exam grades, subject grades, interests, skills and study preferences.
- Automatically determined subject coefficients where supported by the questionnaire.
- Read-only student profile generated from questionnaire answers, with corrections made through the questionnaire.
- Personalized, ranked academic recommendations with compatibility scores and explanations.
- Detailed programme cards with institutions, city, sector, duration, tuition, admission information and supporting sources.
- Comparison of up to four selected recommendations.
- Visual academic pathways from the Baccalaureate to the student's career goal.
- Independent Evidence Search for documentary information, admission requirements, tuition and educational programmes.
- Responsive English-language interface with guided navigation and progress indicators.

## 🧭 Student journey

```mermaid
flowchart TD
    A["Questionnaire"] --> B["Profile"]
    B --> C["Recommendations"]
    C --> D["Compare"]
    D --> E["Pathways"]
```

After confirming the questionnaire, the student is automatically taken to Profile. The Continue buttons guide the student through the remaining steps. Dashboard and Evidence Search are accessible independently from the main navigation.

| Step | What the student does |
|---|---|
| Questionnaire | Answers questions about academic background, grades and preferences. |
| Profile | Reviews saved answers and returns to the questionnaire to make corrections. |
| Recommendations | Explores suitable programmes and adds preferred options to comparison. |
| Compare | Reviews the selected programmes in a side-by-side table. |
| Pathways | Visualises possible academic routes towards the stated career goal. |

## 🎯 Recommendation engine

The engine filters incompatible programmes using available Baccalaureate eligibility information, grades and published reference thresholds, location and mobility preferences, institution type and tuition budget. It then ranks relevant programmes by compatibility.

| Scoring criterion | Weight |
|---|---:|
| Interests | 30% |
| Academic grades | 25% |
| Skills | 20% |
| Career objective | 15% |
| Institution-type preference | 10% |
| **Total** | **100%** |

Unknown scoring inputs contribute no points. Published thresholds are applied where available; missing or unconfirmed admission information is explicitly identified. Compatibility is not a probability of admission. Competitive selection, geographic allocation and annual entry requirements may still apply.

## 📚 Academic catalogue and evidence

The updated exploration catalogue includes **306 programmes across 133 represented institutions** at the time of the orientation-experience integration. It incorporates public and private study opportunities in multiple Moroccan cities, including:

- ENSA, ENSAM, ENCG, CPGE, FST and EST.
- Faculties of sciences and medicine.
- Faculties of economics and management.
- Faculties of legal and political sciences.
- Faculties of letters and humanities.
- Private higher education programmes.

The application distinguishes documented criteria from information that requires further verification. Evidence Search combines local TF-IDF/LSA documentary retrieval with keyword matching over updated catalogue records. Results provide source links and identify catalogue summaries separately from indexed evidence.

## 🛠️ Technology stack

| Component | Technology |
|---|---|
| Frontend | React, TypeScript, Vite, Tailwind CSS |
| Backend | Python 3.12+, FastAPI, SQLAlchemy |
| Database | PostgreSQL, Alembic migrations |
| Authentication | JWT bearer tokens, Argon2 password hashing |
| Questionnaire | Python, adaptive rules, optional Gemini enrichment |
| Recommendation | Python, weighted scoring and eligibility constraints |
| Knowledge base | JSON catalogue, Python, NumPy, SciPy, TF-IDF/LSA |
| Deployment configuration | Render API, Neon PostgreSQL, Cloudflare Pages frontend |
| Version control | Git and GitHub |

## 🏗️ Repository structure

```text
PathFinder-AI/
├── frontend/                       # React interface
│   └── src/
├── backend/                        # FastAPI, database and migrations
│   ├── app/
│   ├── migrations/
│   └── tests/
├── ai/
│   ├── chatbot/                    # Adaptive questionnaire and optional enrichment
│   └── recommendation/             # Scoring, constraints, ranking and explanations
├── Pathfinder_P4_Livraison/
│   └── Pathfinder_P4/              # Catalogue, sources and retrieval index
│       ├── data/
│       ├── documents/
│       ├── index/
│       └── src/
├── render.yaml                     # Backend deployment configuration
└── README.md
```

## 🚀 Getting started

### Prerequisites

- Git
- Python 3.12 or newer
- Node.js (a recent supported LTS release) and npm
- PostgreSQL running locally or a configured hosted PostgreSQL database

### 1. Clone the repository

```bash
git clone https://github.com/hibaelahmadi/PathFinder-AI.git
cd PathFinder-AI
git switch develop
```

### 2. Configure and start the backend

The following commands are for Windows PowerShell, starting from the repository root.

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Create a PostgreSQL login role named `pathfinder_app` and a database named `pathfinder_db` owned by that role, if they do not already exist. Edit `backend/.env` with your own database connection details and a private JWT signing secret of at least 32 characters. Generate a secret locally with:

```powershell
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(48))"
```

Keep `QUESTIONNAIRE_ENRICH_PROFILE=false` for the basic local setup. Gemini is optional and does not need to be configured for the standard orientation flow.

Apply migrations and start the API:

```powershell
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

- API: http://127.0.0.1:8000
- Swagger documentation: http://127.0.0.1:8000/docs
- Readiness check: http://127.0.0.1:8000/health/ready

For Linux, macOS or WSL, use the virtual environment's `bin/python` instead of `Scripts\python.exe`. See the [backend setup guide](backend/README.md) for further configuration and database instructions.

### 3. Start the frontend

Open a second terminal from the repository root:

```bash
cd frontend
npm ci
npm run dev
```

Open the URL displayed by Vite (normally http://localhost:5173). Keep both servers running. Register a student account, complete the questionnaire and confirm your answers to begin the orientation journey.

Never commit `.env`, database passwords, JWT signing secrets or Gemini API keys.

## 🔌 Main API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /auth/register | Create a student account |
| POST | /auth/login | Authenticate |
| GET | /auth/me | Read the current account |
| POST | /sessions | Start a questionnaire |
| GET | /sessions/{session_id}/state | Read questionnaire state and profile |
| POST | /sessions/{session_id}/actions | Answer, correct, confirm or reopen |
| GET | /sessions/{session_id}/recommendations | Get ranked recommendations |
| GET | /catalogue/programs | Browse the catalogue |
| GET | /catalogue/programs/{program_id} | Retrieve a detailed programme card |
| POST | /catalogue/evidence | Search supporting evidence |

Protected endpoints require a bearer access token. The confirmed questionnaire session is the source of the profile used for recommendations. The catalogue is loaded from the P4 delivery, not automatically imported into PostgreSQL.

## 🧪 Tests

From the repository root, after installing backend dependencies:

```powershell
.\backend\.venv\Scripts\python.exe -X utf8 -m unittest discover -s ai/chatbot -p "test*.py"
.\backend\.venv\Scripts\python.exe -X utf8 -m unittest discover -s ai/recommendation -p "test*.py"
```

Backend tests:

```powershell
cd backend
.\.venv\Scripts\python.exe -m pytest
```

Frontend production build:

```bash
cd frontend
npm run build
```

The orientation-experience integration passed 130 questionnaire and recommendation unit tests, and the frontend production build succeeded during local verification. Database integration and cloud deployment require their own configured environments and checks.

## 🌐 Deployment

The repository includes a deployment configuration for the FastAPI service on Render, with hosted PostgreSQL (such as Neon) and a frontend deployed to Cloudflare Pages.

- Backend deployment targets the `develop` branch in `render.yaml`.
- Configure PostgreSQL connection settings, a stable JWT secret and allowed frontend origins in the hosting environment.
- Build the frontend from `frontend/` with `npm run build` and publish `dist/`.
- Set `VITE_API_URL` to the actual deployed API URL, without an `/api` suffix.
- Verify API readiness and the complete student journey before sharing a public link.

See [backend deployment instructions](backend/README.md#render--neon-postgresql--cloudflare-pages-preparation). Publishing code to GitHub alone does not deploy the application.

## 👥 Team

This project is developed by five engineering students.

| Member | Responsibility |
|---|---|
| HibaAoura | Frontend & UX/UI |
| Zineb | Backend & API |
| Nada | AI Chatbot |
| Hafssa | Data Engineering & Knowledge Base |
| Hibael | Recommendation Engine & Testing |

## 🤝 Collaboration workflow

1. Create a feature branch from `develop`.
2. Commit and push focused changes.
3. Open a pull request targeting `develop`.
4. Review and test before merging; promote reviewed, stable releases to `main` when appropriate.

## ⚠️ Disclaimer

PathFinder AI supports educational orientation; it does not guarantee admission, scholarships or employment. Programme availability, fees, admission requirements and progression pathways must be confirmed with the relevant official institution. Historical or incomplete information is marked for verification.

---

**PathFinder AI — Helping students find their path.**

# PathFinder AI — Frontend

## Overview

The PathFinder AI frontend provides an interactive,
modern and user-friendly web interface designed to help
Moroccan students explore academic opportunities after
obtaining their baccalaureate.

The application guides students through a personalized
orientation journey, from completing their academic
questionnaire to discovering suitable institutions,
comparing academic programs and visualizing possible
career pathways.

The frontend communicates with the FastAPI backend,
the questionnaire module, the academic catalogue
and the recommendation engine.

## Technologies

| Technology | Purpose |
|---|---|
| React 19 | User interface development |
| TypeScript | Type-safe development |
| Vite | Development server and build tool |
| Tailwind CSS | Interface styling |
| CSS | Custom design and responsive layouts |
| React Context | Authentication state management |
| Fetch API | Backend communication |
| Oxlint | Code quality |
| npm | Dependency management |

## Main Features

- Modern and responsive user interface.
- English-language interface.
- Student registration and authentication.
- Interactive dashboard.
- Guided academic orientation journey.
- Adaptive questionnaire.
- Automatic examination coefficients.
- Read-only student profile.
- Personalized academic recommendations.
- Compatibility percentages.
- Detailed academic program cards.
- Official institutional sources.
- Academic program comparison.
- Interactive academic pathway diagrams.
- Evidence-based information search.
- Loading, error and empty-state feedback.

## Application Structure

```text
frontend/
├── public/
├── src/
│   ├── assets/
│   ├── components/
│   │   ├── admin/
│   │   ├── auth/
│   │   ├── chat/
│   │   ├── common/
│   │   ├── compare/
│   │   ├── dashboard/
│   │   ├── layout/
│   │   ├── pathways/
│   │   ├── profile/
│   │   ├── questionnaire/
│   │   └── recommendations/
│   ├── contexts/
│   ├── hooks/
│   ├── services/
│   ├── types/
│   ├── utils/
│   ├── App.tsx
│   ├── App.css
│   ├── index.css
│   ├── journey.css
│   └── main.tsx
├── index.html
├── package.json
├── package-lock.json
├── vite.config.ts
├── tsconfig.json
└── README.md
```

## Application Navigation

The main navigation header includes:

- Dashboard.
- Evidence Search.
- Sign in or Sign out.

An additional Admin entry is available for authenticated
users with the administrator role.

The main orientation features are organized into
a dedicated five-step guided journey.

## Student Orientation Journey

```mermaid
flowchart TD
    A[Dashboard] --> B[1. Questionnaire]
    B --> C[2. Profile]
    C --> D[3. Recommendations]
    D --> E[4. Compare]
    E --> F[5. Pathways]
    A --> G[Evidence Search]
```

The journey includes:

- Step indicators.
- Progress bar.
- Current step highlighting.
- Previous and next step controls.
- Confirmation and selection requirements.
- Automatic navigation to the profile after questionnaire
  confirmation.

Evidence Search remains independently accessible from
the main navigation header.

## Authentication

Students can create an account or sign in using
their email address and password.

The authentication interface supports:

- Account registration.
- User login.
- User logout.
- Authentication state management.
- Protected application features.
- Student and administrator roles.
- Authentication error feedback.

Passwords must contain at least 8 characters
and no more than 128 characters.

Authentication is handled by the FastAPI backend
using JWT access tokens.

## Dashboard

The dashboard is the main entry point of PathFinder AI.

It introduces the academic orientation platform
and allows students to:

- Start the orientation journey.
- Access questionnaire sessions.
- Discover the application features.
- Resume their academic orientation process.
- Access the Evidence Search feature.

## Step 1 — Questionnaire

The questionnaire collects academic and personal
information through a structured English-language
interface.

Students provide:

- Moroccan baccalaureate stream.
- National examination grade.
- Regional examination grade.
- Individual examination subject grades.
- Academic interests.
- Student skills.
- Career objective.
- Preferred study city.
- Additional preferred cities.
- Willingness to relocate.
- Institution preference.
- Maximum annual tuition budget.

The questionnaire provides predefined answer choices
for preference questions and numeric input fields
for examination grades.

### Adaptive Academic Questions

The application displays examination subjects
according to the selected baccalaureate stream.

Regional and national examination subjects
are managed separately.

Subject coefficients are automatically assigned
by the questionnaire module.

Students can enter decimal grades between 0 and 20.

### Saved Answers

Previously submitted answers are displayed
in the Saved Answers section.

Students can correct individual answers using
the Correct button.

Confirmed questionnaires must be reopened before
their answers can be modified.

When the questionnaire is confirmed successfully,
the student is automatically redirected to
the Student Profile page.

## Step 2 — Student Profile

The Student Profile page displays the information
collected during the questionnaire.

The information is organized into:

- Baccalaureate information.
- Regional examination subjects.
- National examination subjects.
- Interests, skills and career objective.
- Study preferences.

The profile includes a completion indicator.

The Student Profile page is read-only.

Students must return to the questionnaire
to correct their answers and confirm the
updated profile.

The confirmed profile is used by the
recommendation engine.

## Step 3 — Recommendations

The Recommendations page displays personalized
academic opportunities according to the confirmed
student profile.

The recommendation engine considers:

- Baccalaureate stream.
- National and regional examination grades.
- Individual subject grades.
- Academic interests.
- Student skills.
- Career objective.
- Preferred cities.
- Mobility preferences.
- Public or private institution preference.
- Annual tuition budget.
- Available admission requirements.

### Recommendation Cards

Each recommendation card displays:

- Compatibility percentage.
- Institution name.
- Academic program name.
- Why this matches your profile.
- Inspect Card & Official Source button.

Technical program identifiers are not displayed
as part of the main recommendation card.

The compatibility score represents alignment
with the student profile.

It does not represent an admission probability.

### Detailed Program Cards

The Inspect Card & Official Source button opens
a detailed program window.

Available information includes:

- Institution name.
- Academic program.
- City.
- Institution sector.
- Academic field.
- Degree type.
- Academic cycle.
- Program duration.
- Annual tuition fees.
- Admission requirements.
- Eligibility status.
- Career opportunities.
- Verification notices.
- Official documentary sources.

Students can open the available sources
to verify academic information.

An Add to Comparison button is available
inside the detailed program card.

## Step 4 — Compare

The Compare page displays only the academic
recommendations selected by the student.

Students can select up to four programs
for comparison.

The comparison is presented in a structured table.

Available comparison criteria include:

- Institution name.
- Academic program.
- City.
- Institution sector.
- Academic field.
- Degree and academic cycle.
- Program duration.
- Annual tuition fees.
- Admission information.
- Compatibility score.

Students can remove selected programs or return
to the Recommendations page to modify their selection.

## Step 5 — Academic Pathways

The Pathways page visualizes possible academic
routes based on selected recommendations and
the student's professional objective.

Each pathway presents the possible progression
from the baccalaureate to a future career.

For example:

```mermaid
flowchart TD
    A[Baccalaureate] --> B[ENSA]
    A --> C[CPGE]
    A --> D[Computer Science Degree]
    B --> E[Engineering Cycle]
    C --> F[Engineering School Admission]
    F --> E
    D --> G[Master or Engineering School]
    E --> H[Computer Science Career]
    G --> H
```

Depending on the selected program, pathways may include:

- Preparatory cycles.
- Engineering entrance examinations.
- Engineering studies.
- Bachelor's degrees.
- Master's degrees.
- Medical studies.
- Professional qualifications.
- Career opportunities.

The diagrams represent possible academic routes.

Competitive admission and progression requirements
must be verified using official sources.

## Evidence Search

Evidence Search allows students to explore
documented academic information from the P4 catalogue.

Students can search for:

- Universities and higher education institutions.
- Academic programs.
- Admission requirements.
- Tuition fees.
- Baccalaureate eligibility.
- Academic pathways.
- Career opportunities.

Example queries:

```text
ENSA Marrakech admission requirements
Medicine faculties in Morocco
Artificial Intelligence programs in Casablanca
CPGE admission requirements
Private university tuition fees
```

The backend retrieves relevant evidence using
the P4 hybrid search system.

Results may include documentary information,
source references, verification status and
search relevance scores.

Students can access the available official sources
to verify the information.

Evidence Search is separate from the five-step
orientation journey.

## User Interface Design

The frontend uses a modern visual identity
designed to simplify academic orientation.

The interface includes:

- Blue and emerald green gradients.
- Rounded cards and containers.
- Clear visual hierarchy.
- Responsive page layouts.
- Interactive buttons.
- Progress indicators.
- Compatibility indicators.
- Detailed information windows.
- Structured comparison tables.
- Academic pathway diagrams.
- Loading and error messages.

The main styling files are:

| File | Purpose |
|---|---|
| `index.css` | Global styling |
| `App.css` | Application layout and components |
| `journey.css` | Orientation journey styling |
| `selectedPathways.css` | Academic pathway diagrams |

## Component Architecture

The application uses reusable React components
and separates presentation, application state
and backend communication.

| Component | Responsibility |
|---|---|
| `Header.tsx` | Main navigation and account controls |
| `Dashboard.tsx` | Application landing page |
| `AuthForm.tsx` | Registration and login |
| `QuestionnairePanel.tsx` | Interactive questionnaire |
| `ProfilePage.tsx` | Read-only student profile |
| `RecommendationsPage.tsx` | Personalized recommendations |
| `ComparePage.tsx` | Selected program comparison |
| `SelectedPathwaysPage.tsx` | Academic pathway diagrams |
| `ProgramCardModal.tsx` | Detailed program information |
| `ChatPanel.tsx` | Evidence Search interface |
| `StateFeedback.tsx` | Loading, error and empty states |
| `AdminPage.tsx` | Administrator interface |

## State Management

The frontend uses React hooks and Context
to manage application state.

### Authentication Context

`AuthContext.tsx` manages authentication
information, the current user and account actions.

### Questionnaire Hook

`useQuestionnaire.ts` manages questionnaire
sessions, answers, corrections, confirmation
and communication with the backend.

### Application State

`App.tsx` manages:

- Application navigation.
- Orientation journey steps.
- Selected questionnaire session.
- Selected comparison programs.
- Program card windows.
- Authentication access controls.

## API Services

Backend communication is organized into
dedicated service modules.

| Service | Responsibility |
|---|---|
| `api.ts` | Backend API base URL |
| `http.ts` | HTTP requests and error handling |
| `authService.ts` | Authentication requests |
| `authStorage.ts` | Authentication storage |
| `profileService.ts` | Student profile requests |
| `sessionService.ts` | Questionnaire session requests |
| `recommendationService.ts` | Personalized recommendations |
| `catalogueService.ts` | Programme cards and evidence retrieval |

## Backend API Integration

The frontend communicates with the main
FastAPI application.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/auth/register` | Student registration |
| POST | `/auth/login` | User authentication |
| GET | `/auth/me` | Current user information |
| POST | `/sessions` | Start questionnaire |
| GET | `/sessions` | Retrieve questionnaire sessions |
| GET | `/sessions/{session_id}/state` | Retrieve questionnaire state |
| POST | `/sessions/{session_id}/actions` | Answer, correct or confirm |
| GET | `/sessions/{session_id}/recommendations` | Personalized recommendations |
| GET | `/catalogue/programs/{program_id}` | Detailed program card |
| GET | `/catalogue/vocabulary/current` | Academic vocabulary |
| POST | `/catalogue/evidence` | Search academic evidence |

Protected requests include a JWT bearer token.

The frontend handles API errors and displays
appropriate feedback to the user.

## Installation Requirements

Before running the frontend, install:

- Node.js compatible with the installed Vite version.
- npm.
- Git.

The PathFinder AI backend must also be configured
and running for the full application experience.

See the backend README for PostgreSQL configuration
and backend installation instructions.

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
cd frontend
```

Install the frontend dependencies:

```bash
npm ci
```

## Running the Frontend

Start the frontend development server:

```bash
npm run dev
```

Open the application in your browser:

```text
http://localhost:5173
```

If port 5173 is already in use, Vite may select
another available port.

Use the URL displayed in the terminal.

## Running the Complete Application

The frontend and backend must run simultaneously.

### Terminal 1 — Backend

From the repository root:

```bash
cd backend
```

Activate the configured Python virtual environment
and ensure the PostgreSQL database is running.

Apply any pending database migrations:

```bash
python -m alembic upgrade head
```

Start the FastAPI server:

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

### Terminal 2 — Frontend

From the repository root:

```bash
cd frontend
npm ci
npm run dev
```

The frontend should now communicate with the
running backend.

## Development Proxy

The Vite configuration forwards frontend
requests beginning with:

```text
/api/
```

to the local FastAPI backend:

```text
http://127.0.0.1:8000
```

The `/api` prefix is removed before forwarding.

This configuration is defined in `vite.config.ts`.

No additional API URL configuration is required
for the default local development setup.

## Environment Configuration

The frontend supports the following optional
environment variable:

```dotenv
VITE_API_URL=/api
```

The default value uses the Vite development proxy.

For a deployed backend, configure:

```dotenv
VITE_API_URL=https://your-api.onrender.com
```

Replace the example URL with the actual
deployed backend address.

Frontend environment variables are publicly accessible
in the generated application bundle.

Never store database passwords, private API keys
or JWT signing secrets in frontend environment variables.

## Production Build

Generate the production application:

```bash
npm run build
```

The build command performs TypeScript compilation
and generates optimized static assets.

The production output is available in:

```text
frontend/dist/
```

To preview the production build locally:

```bash
npm run preview
```

API requests require an accessible backend
and the appropriate API URL configuration.

## Code Quality

Run the frontend linting tool:

```bash
npm run lint
```

The project uses Oxlint to identify
code quality issues.

TypeScript compilation is also included
in the production build command.

## Functional Verification

Before releasing a new frontend version,
verify the following scenarios:

- Student registration.
- Student login and logout.
- Questionnaire session creation.
- Baccalaureate stream selection.
- Adaptive examination subjects.
- Decimal grade input.
- Automatic subject coefficients.
- Answer correction.
- Questionnaire confirmation.
- Automatic navigation to Student Profile.
- Personalized recommendations.
- Public and private institution filtering.
- Geographic and budget constraints.
- Detailed program cards.
- Official source access.
- Adding recommendations to comparison.
- Selected program comparison.
- Academic pathway diagrams.
- Evidence Search.
- Responsive interface behavior.
- Loading and error handling.

Use fictitious student information for testing.

## Deployment

The frontend is prepared for static hosting.

A possible deployment architecture is:

| Component | Platform |
|---|---|
| Frontend | Cloudflare Pages |
| Backend | Render |
| PostgreSQL database | Neon |
| Source control | GitHub |

### Frontend Build Configuration

| Setting | Value |
|---|---|
| Root directory | `frontend` |
| Build command | `npm run build` |
| Output directory | `dist` |
| API environment variable | `VITE_API_URL` |

The backend must allow requests from
the actual deployed frontend origin.

The deployment configuration does not automatically
create a live public website.

## Troubleshooting

| Problem | Possible Solution |
|---|---|
| Frontend does not start | Check Node.js and npm dependencies |
| Backend connection refused | Start FastAPI on port 8000 |
| Registration or login error | Check backend and database configuration |
| CORS error | Verify backend CORS origins |
| Profile unavailable | Complete and confirm the questionnaire |
| Recommendations unavailable | Confirm the questionnaire session |
| Empty comparison table | Add recommendations to comparison |
| Pathways unavailable | Select at least one recommendation |
| Evidence Search unavailable | Check P4 catalogue and retrieval index |
| Production build fails | Run TypeScript compilation and lint checks |

## Team Integration

| Module | Responsibility |
|---|---|
| P1 — Frontend | User interface and user experience |
| P2 — Questionnaire | Student information collection |
| P3 — Backend | API, authentication and persistence |
| P4 — Database and RAG | Academic data and evidence retrieval |
| P5 — Recommendation Engine | Personalized recommendations |

## Limitations

PathFinder AI is an academic orientation
and decision-support platform.

Recommendation compatibility scores do not
guarantee admission.

Academic programs, admission conditions,
tuition fees and institutional information
may change over time.

Students should consult official institutional
sources before making academic decisions.

---

**PathFinder AI — Helping students find their path.**

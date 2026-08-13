# AapdaSahayak

**AI-Powered Multilingual Disaster Response & Volunteer Coordination Platform**
*Hackathon MVP — Phase 1: Project setup, database, authentication*

> ⚠️ This is an independent hackathon prototype. It is **not officially
> affiliated with NDMA** or any government agency. Government alerts in
> this app are simulated demo data for presentation purposes.

---

## 1. Architecture

```
Citizen / Volunteer / Authority (React SPA)
              │  REST (JSON) + JWT
              ▼
        FastAPI backend  ──▶  SQLite database
              │
              ├── AI incident-analysis service (rule-based, LLM-optional)
              ├── Volunteer matching service
              └── Government alert service (mock data, pluggable later)
```

- **Frontend**: single-page React app. Talks to the backend only via REST.
- **Backend**: FastAPI app exposing versioned REST routes under `/api/...`,
  backed by SQLAlchemy models and a SQLite file database (zero setup).
- **Auth**: JWT bearer tokens. Passwords hashed with bcrypt. Roles
  (`citizen`, `volunteer`, `authority`) enforced both client-side (route
  guards) and server-side (`require_role` dependency).
- **AI / matching / government-alert services** are implemented as
  separate, swappable modules (`app/ai`, later phases) so real ML models
  or an official government API can be dropped in without touching the
  rest of the app.

## 2. Technology choices

| Layer      | Choice                                   | Why |
|------------|-------------------------------------------|-----|
| Frontend   | React + Vite + TypeScript + Tailwind CSS  | Fast dev loop, no paid tooling, easy to theme for an emergency-response look |
| Backend    | FastAPI (Python)                          | Async, auto-generated OpenAPI docs at `/docs`, great for a hackathon pace |
| Database   | SQLite + SQLAlchemy                       | Zero setup, file-based, swappable for Postgres later via `DATABASE_URL` |
| Map        | Leaflet.js + OpenStreetMap                | No paid API key required |
| Auth       | JWT (python-jose) + bcrypt (passlib)      | Standard, stateless, simple to demo |

## 3. Folder structure

```
/frontend
  /src
    /components     shared UI (Navbar, ProtectedRoute, ...)
    /pages          route-level screens (Home, Login, dashboards, ...)
    /layouts        (added as dashboards grow)
    /services       api.ts — typed HTTP client
    /hooks          (added in later phases)
    /locales        i18n translation JSON files (Phase 10)
    /context        AuthContext (global auth state)
    /utils

/backend
  /app
    /routes         FastAPI routers (auth.py, system.py, ...)
    /models         SQLAlchemy models — one file per entity
    /schemas        Pydantic request/response schemas
    /services       (added in later phases: matching, verification...)
    /ai             AI incident-analysis service (Phase 4)
    /utils          security.py (hashing/JWT), deps.py (auth guards)
    /database       session.py (engine/session/Base)
  seed_phase1.py     creates 3 demo accounts (one per role)
  requirements.txt
  .env.example

/docs
README.md
```

## 4. Database schema (Phase 1)

All 11 tables from the spec are modeled now so later phases only add
logic, not schema changes:

- `users` — base account for every role
- `volunteers` — extends a user with volunteer-specific fields
- `citizen_reports` — raw report submitted by a citizen
- `incidents` — AI-analyzed record derived from a report
- `government_alerts` — simulated official alerts
- `emergency_tasks` — units of work against an incident
- `task_assignments` — volunteer ↔ task links with AI match score
- `resolution_reports` — completion evidence + citizen confirmation
- `shelters`, `hospitals`, `resources` — "Find help near me" data

Only `users` has business logic wired up in Phase 1 (registration/login).
The rest exist as schema, ready for Phases 2–12.

## 5. Installation requirements

- Python 3.10+
- Node.js 18+ and npm
- No paid services, no API keys required to run the MVP

## 6. Exact commands to set up and run

### Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python seed_phase1.py           # creates 3 demo accounts
uvicorn app.main:app --reload --port 8000
```

Backend will be live at **http://localhost:8000** (interactive API docs
at **http://localhost:8000/docs**).

### Frontend

In a second terminal:

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Frontend will be live at **http://localhost:5173**.

### Demo logins (created by `seed_phase1.py`)

| Role      | Email               | Password    |
|-----------|----------------------|-------------|
| Citizen   | citizen@demo.com     | password123 |
| Volunteer | volunteer@demo.com   | password123 |
| Authority | authority@demo.com   | password123 |

You can also register a brand-new account from the UI — registration
and login were tested end-to-end (JWT issued, `/api/auth/me` verified,
wrong-password correctly rejected with 401).

## 7. What's implemented in Phase 1

- ✅ Full backend + frontend project scaffolding
- ✅ SQLite database with all 11 tables and relationships
- ✅ JWT authentication (register / login / me) — tested live
- ✅ Role-based access control groundwork (`citizen`, `volunteer`, `authority`)
- ✅ Landing page, login, register, and 3 protected role dashboards (placeholders)
- ✅ CORS, env-based secrets, password hashing

## 8. What's next

Phase 2 — Citizen dashboard content + government alerts module.

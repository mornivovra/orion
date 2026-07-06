# Project Orion

Project Orion is an open-source Mail Operating System: a provider-independent platform for synchronizing, understanding, organizing, and automating email.

The first production provider will be Gmail, but the core is designed so Gmail remains one interchangeable data source rather than the center of the system.

## Sprint 0 Foundation

This repository currently contains the initial architecture skeleton:

- Provider-neutral backend contracts
- Event-driven domain model
- Cleanup classification primitives
- Duplicate and attachment hashing utilities
- FastAPI application shell
- React/Vite frontend shell
- Docker Compose development stack
- GitHub Actions CI
- Architecture and roadmap documentation

## Repository Layout

```text
backend/     FastAPI application and domain modules
frontend/    React, TypeScript, Vite app shell
worker/      Background worker placeholder
providers/   Provider implementations and SDK adapters
plugins/     Plugin SDK and first-party plugins
shared/      Cross-language schemas and contracts
database/    Migrations and seed data
docker/      Container configuration
scripts/     Developer automation
docs/        Architecture, security, API, ADRs, roadmap
tests/       Integration and end-to-end tests
```

## Local Development

Backend:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest
uvicorn orion.main:app --reload
```

Frontend:

```powershell
cd frontend
npm install
npm run dev
```

From the repository root, use these convenience commands:

```powershell
python -m pytest
python -m ruff check backend
python -m mypy backend/src
npm.cmd run build
npm.cmd run audit
```

The backend package lives under `backend/`, and the frontend package lives under `frontend/`.
If you run tool-specific commands directly, run them from the matching folder:

```powershell
cd C:\orion\repo\backend
python -m pytest
python -m ruff check .
python -m mypy src

cd C:\orion\repo\frontend
npm.cmd install
npm.cmd run build
npm.cmd audit --omit=dev
```

Full stack:

```powershell
docker compose up --build
```

The Docker API publishes to `http://localhost:8001` by default to avoid collisions
with a locally running `uvicorn` process on port `8000`. To use a different host
port, set `ORION_API_PORT` before starting Compose:

```powershell
$env:ORION_API_PORT="8010"
docker compose up --build
```

## Guiding Principles

- Security first
- Privacy first
- Provider independent
- Event driven
- Plugin based
- AI assisted, human controlled
- Production quality

## License

License selection is pending. Choose an open-source license before the first public release.

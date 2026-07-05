# Development

## Backend

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest
ruff check .
mypy src
```

## Frontend

```powershell
cd frontend
npm install
npm run dev
```

## Standards

- Keep provider-specific code inside provider adapters.
- Emit events for cross-module workflows.
- Add tests with every behavior change.
- Avoid destructive automation without user approval and audit logs.

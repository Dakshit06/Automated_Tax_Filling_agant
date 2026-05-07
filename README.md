# Automated Tax Filing Agent

Single source of project documentation.

## Project Structure (Refactored)
Top-level folders are now organized by responsibility:

- `backend/`: FastAPI API, database, migrations, backend tests, backend scripts
- `frontend/`: Vue + Vite application, frontend configs, frontend scripts
- `agents/`: AutoGen agent code and related artifacts
- `env/`: centralized environment templates and environment config copies
- `samples/`: sample JSON/data files used for testing and demos
- `scripts/`: project utility scripts
- `scripts/windows/`: Windows `.bat` / `.ps1` execution helpers
- `scripts/verification/`: verification and validation Python scripts
- `assets/`: project assets and reference documents
- `rust-engine/`: Rust module

## File Understanding Summary
You asked to understand and optimize these categories. This is how they are handled now:

- Example files:
  - `env/.env.example`
- Sample files:
  - `samples/sdui_response.json`
  - backend sample datasets remain under `backend/data/`
- Verify files:
  - moved to `scripts/verification/`
- `.env` files:
  - centralized copies under `env/backend/.env.dev` and `env/backend/.env.prod`
  - compatibility copies are still kept in `backend/`
- Test files:
  - backend tests stay under `backend/tests/`
  - additional verification tests are in `scripts/verification/`
- BAT / PowerShell files:
  - moved to `scripts/windows/`

## Documentation Rule
This repository follows a one-Markdown-file policy:

- Allowed Markdown file: `README.md` only
- All other `.md` files are removed
- If new documentation is needed, append/update this file
- Validation command:
  - `bash scripts/check_markdown_policy.sh`
  - or from frontend: `npm run check:docs` inside `frontend/`

## Backend Quick Start
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```

## Frontend Quick Start
```bash
cd frontend
npm install
npm run dev
```

## Default Local URLs
- Frontend: `http://localhost:5173`
- Backend API: `http://localhost:8000`
- API docs: `http://localhost:8000/api/docs`

## Database Policy
- Database engine: PostgreSQL only
- Non-PostgreSQL connection URLs are rejected in runtime and migrations

## Important Commands
Frontend:
```bash
cd frontend
npm run dev
npm run build
npm run lint
npm run test:agents
npm run check:docs
```

Backend:
```bash
cd backend
pytest -q
alembic upgrade head
python test_db_connection.py
```

Policy checks:
```bash
bash scripts/check_markdown_policy.sh
```

## Notes on Refactor Safety
- Core backend and frontend runtime code paths were preserved.
- Reorganization focused on root-level clarity and category-based grouping.
- Environment centralization was added without breaking existing backend references.

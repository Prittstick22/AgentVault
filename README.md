# AgentVault

Development skeleton for a hackathon project. Confirm starter-code eligibility with organisers before use. No challenge-specific functionality is implemented.

## Quick start
Install Git and Docker Desktop. Copy `.env.example` to `.env` (PowerShell: `Copy-Item .env.example .env`; macOS/Linux: `cp .env.example .env`). Run `docker compose --profile automation up --build`.

- Frontend: http://localhost:5173
- Backend health: http://localhost:8000/health
- API docs: http://localhost:8000/docs
- n8n: http://localhost:5678

Run `docker compose exec backend python -m pytest -q` and `docker compose exec frontend npm run build`. Stop with `docker compose --profile automation down`.

Read AGENTS.md, CONTRIBUTING.md and docs/ before development. Keep all secrets local. Use synthetic or authorised data only.

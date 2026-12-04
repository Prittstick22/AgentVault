# AgentVault

Generic hackathon development skeleton. Confirm starter-code eligibility before use. No challenge-specific functionality is implemented.

## Start
Install Git and Docker Desktop. Copy `.env.example` to `.env` (PowerShell: `Copy-Item .env.example .env`; macOS/Linux: `cp .env.example .env`). Run `docker compose --profile automation up --build`.

Frontend: http://localhost:5173; API: http://localhost:8000/docs; n8n: http://localhost:5678.

Tests: `docker compose exec backend python -m pytest -q`; frontend build: `docker compose exec frontend npm run build`. Stop: `docker compose --profile automation down`.

Read AGENTS.md, CONTRIBUTING.md and docs/ before development. No real financial data or credentials in Git.

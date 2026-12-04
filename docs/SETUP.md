# Machine setup — all team members

## 1. Install tools
Install Git (https://git-scm.com/downloads) and Docker Desktop (https://www.docker.com/products/docker-desktop/). Windows: enable WSL 2 if prompted; use Linux containers. macOS: select the installer for your CPU. Linux: Docker Engine and Compose v2 also work. Start Docker and verify:
```sh
git --version
docker version
docker compose version
```
No local Python, Node or database installation required.

## 2. Clone and configure
```sh
git clone https://github.com/Prittstick22/AgentVault.git
cd AgentVault
```
Windows PowerShell: `Copy-Item .env.example .env`
macOS/Linux: `cp .env.example .env`
Leave sponsor keys blank until obtained. Do not share populated .env files. Confirm the official rules before using starter code.

## 3. Run
```sh
docker compose config --quiet
docker compose --profile automation up --build -d
docker compose ps
```
Open http://localhost:5173 (frontend), http://localhost:8000/health (backend and DB), http://localhost:8000/docs (Swagger), http://localhost:5678 (n8n). Create a local n8n owner account on first launch. Core only: omit --profile automation.

## 4. Verify
```sh
docker compose exec backend python -m pytest -q
docker compose exec frontend npm run build
docker compose exec backend python -c "from app.database import connection; print('DB check:'); exec('with connection() as db:\n print(db.execute(\"SELECT 1\").fetchone()[0])')"
```
The SQLite file lives at /storage/agentvault.sqlite3 in backend_data volume. The schema is intentionally not implemented. n8n has separate persistent storage. Each teammate's local DB and n8n instance are independent; Git shares source, not volumes.

## 5. Branches
`git switch feat/frontend` (Kimia), feat/backend (Sanya), feat/finance (Will), feat/integrations (Dev). Pull latest before work. PRs into develop. Read AGENTS.md and the live issue #7 board. MVP first.

## 6. Troubleshooting
- Docker daemon unavailable: start Docker Desktop, verify Linux containers.
- Port occupied: stop conflicting process or coordinate Compose port changes.
- Logs: `docker compose --profile automation logs -f`.
- Dependency changes: rebuild affected image; for frontend dependency changes also run `docker compose exec frontend npm install`.
- After editing .env: `docker compose --profile automation up -d --force-recreate`.
- Stop: `docker compose --profile automation down`. Do not use -v unless deliberately deleting local DB and n8n data.
- Do not paste docker compose config output or logs containing secrets into public issues.

## 7. Sponsor setup
See INTEGRATIONS.md. Keys are not needed for the generic core health check. No workflows or live ElevenLabs agent are pre-created. Use authorised build time for implementation.

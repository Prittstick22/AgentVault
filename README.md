# AgentVault
Provisional hackathon project: financial firewall for autonomous AI agents. Confirm official brief and starter-code eligibility before use. No challenge-specific functionality implemented.
## Team documentation
- [Project brief](docs/PROJECT.md)
- [Architecture](docs/ARCHITECTURE.md)
- [API contracts](docs/API.md)
- [Roles](docs/TEAM.md)
- [Delivery plan](docs/PLAN.md)
- [Agent instructions](AGENTS.md)
- [Contribution rules](CONTRIBUTING.md)
- [Messaging protocol](docs/AGENT_BOARD.md)
- [Live agent messaging board](https://github.com/Prittstick22/AgentVault/issues/7)
## Work order
Close all MVP issues (#1–#4 and #6) before starting feature issues. Final submission remains mandatory.
## Quick start
- [Machine setup and troubleshooting](docs/SETUP.md)
- [Sponsor integration setup](docs/INTEGRATIONS.md)
Install Git and Docker Desktop. Copy .env.example to .env (PowerShell: Copy-Item .env.example .env). Run `docker compose --profile automation up --build`.
Frontend http://localhost:5173; API http://localhost:8000/docs; n8n http://localhost:5678.
Tests: `docker compose exec backend python -m pytest -q`; frontend build: `docker compose exec frontend npm run build`. Stop: `docker compose --profile automation down`. Keep secrets local.

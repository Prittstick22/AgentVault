# Architecture (proposal)
React/Vite -> FastAPI -> financial policy engine -> simulated execution/state store. AI agent proposes actions via API; independent policy engine validates against trusted records; UI reads state and audit history. Optional n8n and ElevenLabs use controlled API endpoints, never bypass gateway.
Docker Compose: frontend 5173, backend 8000, optional n8n 5678. Browser uses /api via Vite proxy; service-to-service backend URL http://backend:8000. SQLite volume /storage. Secrets in local .env only. External content is untrusted, including invoice text and agent messages.
MVP gate: integrated flow and tests pass on develop before optional integrations. See PROJECT.md, API.md, TEAM.md, PLAN.md.

Database bootstrap uses Python sqlite3 with foreign keys and WAL; persisted in backend_data. No application tables until authorised build. See SETUP.md and INTEGRATIONS.md.

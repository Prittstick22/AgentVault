# Sponsor integration setup (infrastructure only)
## n8n
Docker profile automation starts a local n8n instance. Open http://localhost:5678 and create your owner account. The version is pinned in .env.example to 3.4.4; verify the image pulls on your machine. The backend can address n8n at http://n8n:5678, and n8n can address backend at http://backend:8000. localhost inside a container means that container.
After MVP gate, create workflows in n8n, add credentials through its UI, and export sanitised workflow JSON into workflows/. Set N8N_WEBHOOK_URL to the internal production webhook URL after activation. N8N_API_KEY is optional for management API access, not needed to start n8n. Test and production webhook URLs differ. Never commit credentials or execution data.
## ElevenLabs
Create/access sponsor account, obtain API key and store ELEVENLABS_API_KEY in .env. Set agent ID and voice ID after creating them during authorised work. Server requests use ELEVENLABS_BASE_URL and xi-api-key header; do not expose keys through frontend or VITE variables. Browser voice sessions require short-lived authorised credentials where applicable. Cloud server tools cannot call localhost; use an authenticated HTTPS endpoint or approved tunnel only if needed. Do not expose the entire local stack or accept voice alone as payment authorisation.
## LLM
Select provider/model from official brief. Populate relevant key in .env. Keep tool permissions least privilege.
## Security
Local dev only; no real funds, real customer records or production credentials. Integration webhook secret and public backend URL are placeholders, not implemented authentication. Optional sponsor functionality begins only after MVP gate.

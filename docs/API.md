# Proposed API contract — v0 (not implemented)
Confirm against official brief before coding. Sanya owns schema; changes require agreement from affected owners and announcement on board. Browser uses /api prefix; backend routes below omit prefix. JSON, UTF-8, UTC ISO 8601 timestamps. Monetary amounts are decimal strings and currency ISO 4217; never float. IDs are opaque strings.
## Existing
GET /health -> 200 {"status":"ok"}.
## Proposed MVP
POST /transactions — input {"invoice_id":"inv-1","supplier_id":"sup-1","amount":"2500.00","currency":"GBP","recipient_ref":"verified-ref","agent_id":"agent-1"}; response 201 transaction object (below). Idempotency-Key header required for creation/execution.
GET /transactions — 200 {"items":[transaction objects]}.
GET /transactions/{id} — 200 transaction object.
POST /transactions/{id}/review — authenticated reviewer submits {"decision":"approve" or "reject","reason":"..."}. Returns updated transaction; only escalated items eligible. Hard blocks cannot be overridden.
POST /transactions/{id}/execute — server-controlled simulation; only approved transactions eligible, execute once; return updated transaction.
GET /transactions/{id}/audit — 200 {"items":[{"event_id":"evt-1","type":"evaluated","timestamp":"2026-12-05T11:00:00Z","actor":"policy-engine","reason":"..."}]}.
Transaction object: {"id":"tx-1","invoice_id":"inv-1","supplier_id":"sup-1","amount":"2500.00","currency":"GBP","status":"approved","reasons":["within limit"],"created_at":"2026-12-05T11:00:00Z"}.
Status values: pending, approved, escalated, blocked, rejected, executed. Only server sets status; default deny. No direct agent access to execution credentials. Trusted supplier/policy lookup must be independent of agent input.
Errors: 400 invalid request, 401 unauthenticated, 403 forbidden, 404 missing, 409 state/idempotency conflict, 422 schema validation. Use FastAPI detail response.
## Optional features
Define n8n and ElevenLabs tool contracts only after MVP gate. Review requests must not be equivalent to authenticated approval. Redact sensitive data.

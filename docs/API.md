# Close API v1 — proposal, supersedes payment API
Sanya owns HTTP contract; confirm against actual pack before implementation. Browser /api prefix; backend routes below omit prefix. Decimal strings, ISO currency, UTC times, opaque IDs. Only /health implemented at baseline.
GET /health -> {"status":"ok"}.
POST /runs input {"client_id":"client-id"} -> 201 {"run_id":"r1","status":"pending"}; resolve approved local original pack by ID, not arbitrary paths.
GET /runs/{id} -> {"run_id":"r1","client_id":"client-id","status":"complete","readiness":"needs_review","metrics":[],"records":[],"questions":[],"errors":[]}.
GET /runs/{id}/evidence/{evidence_id} -> evidence.
POST /runs/{id}/questions/{question_id}/answer input {"answer":"human response"} -> {"run_id":"r1","status":"pending"}; persist answer and reprocess affected results.
POST /runs/{id}/sign-off input {"reviewer":"Fiona","note":"..."}; demo review only, reject if blocking questions or incomplete required outputs.
Evidence {"id":"e1","source_file":"bank.csv","locator":"row 12","excerpt":"source text"}. Human answers have question/answer provenance.
Record {"id":"rec1","date":"2026-01-01","description":"example","amount":"12.34","currency":"GBP","category":null,"status":"uncertain","evidence_ids":["e1"],"reason":"classification unclear"}.
Metric {"id":"m1","label":"example total","amount":"12.34","currency":"GBP","record_ids":["rec1"],"evidence_ids":["e1"],"calculation":"sum of included records","status":"provisional"}.
Question {"id":"q1","record_ids":["rec1"],"text":"What was this payment for?","evidence_ids":["e1"],"status":"open","answer":null,"blocking":true}.
Run status pending/running/complete/failed. Readiness needs_review/ready/signed_off. Unknown values null, never guessed or zero-filled. All figures trace to original sources or documented calculations. Persist revisions and errors; no double counting. Exact outputs subject to official route. Optional n8n/ElevenLabs use same controlled question/answer API after MVP; voice not sign-off.
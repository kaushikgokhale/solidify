---
description: "Run the final go-live release gate, confirm rollback readiness, and generate a release record."
---

# /solidify.ship

Perform the final pre-production gate before deploying to real users.

## Instructions
1. Run `solidify validate .` and confirm:
   - Zero critical/P0 failures remain open (`SEC-01`–`SEC-06`, `SCALE-06`, `REL-01`, `REL-05`).
   - Any waived checks are explicitly documented in `.solidify/standards.md` with owner and expiry date.
2. Verify release prerequisites:
   - Clean git status, tagged/identified commit, green CI pipeline.
   - Production environment variables and secrets provisioned in secret manager (never committed).
   - Database migrations are backward-compatible and backups were taken/verified.
   - Observability dashboards (p95 latency, 5xx rate, error tracking) and alerts are active.
   - Exact rollback trigger and command are ready and tested.
3. Fill out `.solidify/templates/release-notes-template.md` and save to `.solidify/audits/release-record.md`.
4. Output a clear **GO** or **NO-GO** recommendation with concise evidence. Never force a ship verdict when P0 blockers remain open.

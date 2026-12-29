# Workflows

Solidify ships 4 opinionated YAML pipelines in `workflows/` (copied into `.solidify/workflows/` on `solidify init`):

1. **`full-production`** — End-to-end hardening across all 5 core pillars plus optional Design Polish.
2. **`mvp-launch`** — Fast launch safety net focused on P0 security (`SEC-01`–`SEC-06`), reliability, idempotency, and pagination.
3. **`security-sprint`** — Focused security pass covering Argon2id, secrets, RBAC, SQL injection, rate limits, and secure cookies.
4. **`polish-sprint`** — Perceived speed (`UX-01`–`UX-06`) plus disciplined visual craft and motion (`POLISH-01`–`POLISH-08`).

View installed workflows anytime with:

```bash
solidify workflows
```

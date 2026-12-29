---
description: "Convert audit findings into a prioritized P0/P1/P2 remediation plan aligned with production standards."
---

# /solidify.plan

Translate `.solidify/audits/audit-report.md` (and any pillar notes) into a concrete engineering remediation blueprint.

## Instructions
1. Read `.solidify/standards.md` and `.solidify/audits/audit-report.md`.
2. Load `.solidify/templates/remediation-plan-template.md`.
3. Group findings into clear rollout waves:
   - **Wave 0 (P0 — Launch Blockers):** critical security fixes, idempotency, backups, baseline integration tests.
   - **Wave 1 (P1 — Speed, Scale & Stability):** pagination, N+1, caching, timeouts, structured logs, statelessness, queues, circuit breakers, auto rollbacks.
   - **Wave 2 (P2 — Efficiency, Observability & Craft):** OpenTelemetry, p95 alerts, Brotli, WebP, lazy-loading, UX states, transitions, optional Design Polish.
4. For each proposed change, specify affected files, required dependencies/env vars, migration risks, rollback notes, and exact verification criteria.
5. Save the plan to `.solidify/plans/remediation-plan.md` and present a concise summary for approval before implementation.
6. Recommend running `/solidify.tasks` next.

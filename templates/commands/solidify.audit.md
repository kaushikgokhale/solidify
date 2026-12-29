---
description: "Run a comprehensive production-readiness audit across all Solidify pillars."
---

# /solidify.audit

Audit the codebase against `.solidify/standards.md` and all 6 Solidify pillars (40 checks total).

## Instructions
1. Run `solidify audit . --output .solidify/audits/latest-heuristic.md` if the CLI is available, to collect fast local signals.
2. Perform a thorough code review across the repository for every pillar (or the pillar passed as an argument):
   - **Fast (`FAST-01`–`FAST-07`):** Redis caching, debounced search, lazy-loaded images, WebP/AVIF, API pagination, N+1 queries, Brotli compression.
   - **Look Good / UX (`UX-01`–`UX-06`):** skeleton loaders, optimistic UI, layout shift prevention (`CLS < 0.1`), responsive layouts, empty states, page transitions.
   - **Secure (`SEC-01`–`SEC-06`):** Argon2id password hashing, server-side API keys, RBAC & ownership checks, SQL injection prevention, rate limiting (`429`), `HttpOnly`/`Secure`/`SameSite` cookies.
   - **Scalable (`SCALE-01`–`SCALE-06`):** horizontal scaling, background job queues, stateless servers, load balancing & health probes, circuit breakers, `Idempotency-Key` enforcement.
   - **Reliable (`REL-01`–`REL-07`):** automated backups & restore runbook, structured JSON logs, OpenTelemetry tracing, explicit API timeouts, integration tests, automated rollbacks, p95 latency monitoring.
   - **Polish (`POLISH-01`–`POLISH-08`, optional):** visual hierarchy, 12-column grid, 3–5 step type scale, one accent color, progressive-enhancement hero depth, staggered reveal, scroll-linked motion, micro-interactions.
3. Record every finding with exact `file:line` evidence, risk, and concrete fix using `.solidify/templates/audit-template.md`.
4. Save the full report to `.solidify/audits/audit-report.md`.
5. Recommend running `/solidify.plan` next (or a focused pillar command like `/solidify.secure`).

## Rules
- Never invent findings. Mark checks `N/A` with a brief reason when truly inapplicable (e.g., no passwords in a read-only static site).
- Never print raw secret values in reports — redact everything except variable name and `file:line`.

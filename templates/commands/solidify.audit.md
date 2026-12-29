---
description: "Run an evidence-backed production-readiness audit across all Solidify pillars or a single pillar."
---

# /solidify.audit

Audit the codebase against `.solidify/memory/standards.md` and Solidify's pillars (all checks, or a single pillar passed as an argument).

## Arguments & Scope
- **Optional pillar argument:** `fast`, `ux`, `secure`, `scale`, `reliable`, or `polish` (e.g., `/solidify.audit secure`).
- Check `.solidify/config.json` for `include_polish`; when `false` and no explicit pillar is passed, skip `POLISH-01`–`POLISH-08` and note them as disabled.
- Treat this command as **strictly read-only** for application code — do not edit source files, configs, or checklists here.

## Instructions
1. **Load context:**
   - Read `.solidify/memory/standards.md` (SLOs, stack profile, documented exceptions), `.solidify/memory/architecture.md` (topology & critical user journeys), `.solidify/memory/decisions.md` (prior decisions/waivers), and `.solidify/templates/audit-template.md`.
   - If `.solidify/memory/standards.md` is missing or full of `TBD` placeholders, note the gap and still complete the audit using conservative production defaults (recommending `/solidify.standards`).
2. **Collect fast heuristic signals (if CLI is available):**
   - Full audit: run `solidify audit . --output .solidify/audits/latest-heuristic.md` (add `--no-polish` if `include_polish` is `false`).
   - Scoped audit: run `solidify audit . --pillar <pillar> --output .solidify/audits/latest-heuristic.md`.
   - Treat heuristic output as a **starting signal only** — it cannot catch logic bugs (e.g., missing RBAC/ownership checks, N+1 loops, node-local state, or weak mock-only tests). Never copy a heuristic `PASS` without checking the real code.
3. **Perform a deep code review** across routes/controllers, auth & session middleware, DB/ORM layer & migrations, HTTP clients, workers/queues, frontend components/assets/CSS, tests, CI workflows, and deployment/infra manifests:
   - **Make It Fast (`FAST-01`–`FAST-07`):** Redis/distributed caching with TTL & invalidation, debounced search + `AbortController`, lazy-loaded below-the-fold images (eager LCP hero), WebP/AVIF + dimensions, API pagination defaults & max cap, N+1 queries & join/filter indexes, Brotli (+ gzip fallback) compression.
   - **Make It Look Good (`UX-01`–`UX-06`):** layout-matched skeleton loaders, optimistic UI with rollback (reversible actions only), layout shift prevention (`CLS < 0.1`), responsive layouts (`360px`–`1440px+`), empty states with CTA, compositor-only transitions respecting `prefers-reduced-motion`.
   - **Make It Secure (`SEC-01`–`SEC-06`):** Argon2id password hashing, zero client/git-leaked API keys (also check public env prefixes and `.gitignore`), server-side RBAC + resource ownership (deny by default), parameterized SQL & allowlisted identifiers, rate limiting (`429` + `Retry-After`), `HttpOnly`/`Secure`/`SameSite` cookies + CSRF defenses.
   - **Make It Scalable (`SCALE-01`–`SCALE-06`):** multi-replica safety & graceful `SIGTERM` shutdown, durable background queues with retries/DLQ, stateless servers (no local sessions/uploads/locks/cron races), load balancing with separate `/health` & `/ready` probes + trusted proxy headers, circuit breakers & bounded fallbacks, atomic `Idempotency-Key` deduplication.
   - **Make It Reliable (`REL-01`–`REL-07`):** automated encrypted off-instance backups & tested restore runbook, structured JSON logs with correlation IDs & PII/secret redaction, OpenTelemetry tracing, explicit connect/read/pool timeouts, CI integration tests covering critical real flows (happy + failure paths), automated deploy rollbacks & expand-contract migrations, `p95`/`p99` latency histograms & `5xx` SLO alerting.
   - **Make It Polished (`POLISH-01`–`POLISH-08`, optional):** visual hierarchy, 12-column grid, 3–5 step type scale, one primary accent color, progressive-enhancement hero depth, staggered reveal (`< 600ms`), restrained scroll-linked motion, and hover/`:focus-visible`/active/disabled/loading micro-interactions.
4. **Classify every check in scope honestly:**
   - Status: `PASS` (verified in code/config), `WARN` (partial, risky, or unverified), `FAIL` (missing or vulnerable), `N/A` (genuinely inapplicable, with brief reason), or `WAIVED` (documented exception in `.solidify/memory/standards.md` with owner & expiry).
   - Prioritize findings consistently:
     - **P0 (Critical):** `SEC-01`–`SEC-04`, `SEC-06`, `SCALE-06`, `REL-01`, plus `SEC-05` on auth/payment routes and `REL-05` if zero critical-flow tests exist, or any finding directly violating an SLO/non-negotiable in `standards.md`.
     - **P1 (High):** remaining `high` checks (`FAST-01`, `FAST-05`, `FAST-06`, `UX-03`, `UX-04`, `SCALE-01`–`SCALE-03`, `SCALE-05`, `REL-02`, `REL-04`, `REL-06`, etc.).
     - **P2 (Medium/Low):** `FAST-02`–`FAST-04`, `FAST-07`, `UX-01`, `UX-02`, `UX-05`, `UX-06`, `SCALE-04`, `REL-03`, `REL-07`, and `POLISH-01`–`POLISH-08`.
   - Record current branch/commit (if git is available), overall score/grade, executive summary (top 3 blockers + ship-readiness verdict), and `file:line` evidence + risk + concrete fix for every finding.
5. **Save the report:**
   - Full audit: `.solidify/audits/audit-report.md`.
   - Scoped `secure` audit: `.solidify/audits/security-audit.md` (matches the `security-sprint` workflow).
   - Other scoped pillar audits: `.solidify/audits/<pillar>-audit.md`.
   - Note any heuristic vs manual disagreements (e.g., heuristic flagged a false positive or missed a logic bug).
6. **Present a concise summary:** top 3 blockers, pillar scorecard, any discovered secrets needing immediate **rotation**, and files saved.

## Guardrails
- Never invent findings or assume behavior from filenames alone; cite exact `file:line` evidence or note what could not be inspected.
- Never print raw secret values, tokens, passwords, or connection strings — redact everything except variable name and `file:line`.
- Flag any leaked secret committed to git history for immediate **rotation** (removing from `HEAD` alone is insufficient).
- Do not modify source files or check off items in `.solidify/checklists/production-readiness.md`.

## Next Step
- Full audit: recommend `/solidify.plan`.
- Scoped audit: recommend the matching pillar command (e.g., `/solidify.secure`) or `/solidify.plan`.

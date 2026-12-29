---
description: "Re-audit, run tests/scans, and verify all hardening fixes against production standards."
---

# /solidify.verify

Independently verify that completed hardening work holds up under static scans, full test suites, builds, and runtime production checks.

## Arguments & Scope
- Accepts an optional pillar argument (`fast`, `ux`, `secure`, `scale`, `reliable`, `polish`) to scope verification.
- Treat this command as **read-only** for application code — report gaps accurately and route fixes back to `/solidify.harden` rather than silently patching code during verification.

## Instructions
1. **Load baseline & config:**
   - Read `.solidify/config.json` (`include_polish`), `.solidify/memory/standards.md` (SLOs & documented exceptions), `.solidify/plans/tasks.md` (if present), and the baseline `.solidify/audits/audit-report.md` (and `latest-heuristic.md` if present).
2. **Run Solidify CLI checks (if available):**
   - Heuristic re-audit: `solidify audit . --output .solidify/audits/verify-heuristic.md` (add `--pillar <pillar>` if scoped, or `--no-polish` if `include_polish` is `false`).
   - Workspace & checklist validation: `solidify validate .`.
   - Compare before/after scores and findings against the baseline report. Remember heuristic `PASS` flags are signals only — confirm real code/test evidence for manual and logic-heavy checks.
3. **Run the project's automated checks** (auto-detect from repo manifests/CI):
   - Full unit & integration test suites (e.g., `pytest`, `npm test`, `pnpm test`, `go test ./...`, `cargo test`).
   - Linter, formatter check, and type checker (e.g., `ruff check`, `eslint`, `tsc --noEmit`, `mypy`).
   - Production build (e.g., `npm run build`, Docker build if feasible).
   - Check git status and ensure no untracked secrets or `.env` files slipped in.
4. **Verify key runtime & static guarantees across every pillar in scope:**
   - **Fast (`FAST-01`–`FAST-07`):** cache hit/miss/invalidation & graceful fallback, search debounce + cancellation, below-the-fold lazy images (eager LCP hero), WebP/AVIF delivery, pagination defaults & hard max cap, N+1 query count bounded, `Content-Encoding: br` (gzip fallback) with `Vary: Accept-Encoding`.
   - **UX (`UX-01`–`UX-06`):** skeleton loaders, optimistic UI rollback on error, reserved media dimensions (`CLS < 0.1`), responsive viewports (`360px` / `768px` / `1440px`), zero-data & error empty states, `prefers-reduced-motion` support.
   - **Secure (`SEC-01`–`SEC-06`):** Argon2id hashing, zero leaked secrets in code/bundles/git, auth `401` and RBAC/ownership `403`, parameterized SQL, rate-limit `429` + `Retry-After`, cookie flags (`HttpOnly`, `Secure`, `SameSite`) + CSRF.
   - **Scale (`SCALE-01`–`SCALE-06`):** multi-replica safety & graceful `SIGTERM` shutdown, background queue retries/DLQ, statelessness (no node-local sessions/uploads/locks), separate `/health` & `/ready` probes + forwarded headers, circuit-breaker open/fallback behavior, duplicate `Idempotency-Key` replay safety.
   - **Reliable (`REL-01`–`REL-07`):** backup schedule & documented restore drill date, structured JSON log fields with redaction, OpenTelemetry trace propagation, explicit HTTP/DB timeouts, passing CI integration tests on critical flows, rollback config & backward-compatible migrations, `p95`/`p99` histograms & alert thresholds.
   - **Polish (`POLISH-01`–`POLISH-08`, if enabled):** visual hierarchy, grid alignment, type scale, single accent contrast (WCAG AA), lazy hero fallback, `< 600ms` staggered reveal, non-hijacking scroll motion, and `:focus-visible`/hover/active/loading micro-interactions.
5. **Audit checklist integrity:**
   - Verify every `- [x] **CHECK-ID**` in `.solidify/checklists/production-readiness.md` is actually backed by evidence.
   - Report any checked item that lacks proof or regressed so it can be unchecked (do not leave false greens).
   - Distinguish **Verified**, **Failed/Regressed**, **Manual Verification Needed** (e.g., staging load test, browser visual sweep, restore drill), and **Waived** (documented in `standards.md` with owner & non-expired date).

## Guardrails
- Never mark unverified checks complete or claim tests/commands passed if you could not run them — state explicitly what was skipped and why.
- Never print raw secret values in verification output.
- Do not silently edit app source code to make verification pass.

## Output & Next Step
Present a **Baseline vs Current Delta** table, exact command exit results, remaining gaps grouped by P0/P1/P2, and manual checks still pending.
- If launch-critical gaps remain: recommend `/solidify.harden` with the specific failed check/task IDs.
- If all launch-critical gates pass: recommend `/solidify.ship`.

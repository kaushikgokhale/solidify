---
description: "Convert audit findings into a prioritized P0/P1/P2 remediation plan aligned with production standards."
---

# /solidify.plan

Translate audit findings into a concrete, dependency-aware engineering remediation blueprint in `.solidify/plans/remediation-plan.md`.

## Inputs & Prerequisites
- Read `.solidify/config.json` (respect `include_polish`).
- Read `.solidify/memory/standards.md` (SLOs, non-negotiables, documented exceptions).
- Read the latest audit report: `.solidify/audits/audit-report.md` (or the scoped `<pillar>-audit.md` / `security-audit.md` if the user specifies a scope).
- Load `.solidify/templates/remediation-plan-template.md`.
- If no audit report exists yet, stop and tell the user to run `/solidify.audit` first.

## Instructions
1. **Filter & reconcile findings:**
   - Include every non-waived `FAIL` and `WARN` finding from the audit.
   - Do **not** schedule checks marked `N/A`, and list checks marked `WAIVED` separately with their owner and expiry date from `.solidify/memory/standards.md` so nothing is silently dropped.
   - Flag any finding that requires human action outside code (e.g., secret rotation, DNS/CDN config, managed DB backup policy, alert routing) explicitly.
2. **Group into rollout waves** consistent with `standards.md` and finding severity:
   - **Wave 0 (P0 — Launch Blockers):** critical security fixes (`SEC-01`–`SEC-04`, `SEC-06`, auth/payment `SEC-05`), `Idempotency-Key` (`SCALE-06`), backups & restore runbook (`REL-01`), and baseline critical-flow integration tests (`REL-05`) needed before making risky refactors.
   - **Wave 1 (P1 — Speed, Scale & Stability):** remaining `SEC-05` tiers, pagination (`FAST-05`), N+1 fixes & indexes (`FAST-06`), Redis caching (`FAST-01`), timeouts (`REL-04`), structured logs (`REL-02`), horizontal scaling (`SCALE-01`), background queues (`SCALE-02`), statelessness (`SCALE-03`), circuit breakers (`SCALE-05`), automated rollbacks (`REL-06`), layout shifts (`UX-03`), and responsive fixes (`UX-04`).
   - **Wave 2 (P2 — Efficiency, Observability & Craft):** OpenTelemetry (`REL-03`), `p95`/`p99` alerts (`REL-07`), load balancing/probes polish (`SCALE-04`), Brotli (`FAST-07`), WebP (`FAST-04`), lazy-loading (`FAST-03`), debounce (`FAST-02`), skeletons (`UX-01`), optimistic UI (`UX-02`), empty states (`UX-05`), transitions (`UX-06`), and optional Design Polish (`POLISH-01`–`POLISH-08` if enabled).
3. **Sequence by real technical dependencies:**
   - Call out shared foundations (e.g., externalizing secrets/config and provisioning Redis before distributed caching, rate limiting, and session externalization; adding integration tests before refactors; expand-contract migrations before column/schema changes).
   - Identify independent tracks that can proceed in parallel (e.g., frontend UX/assets vs backend middleware vs CI/infra).
4. **Detail each proposed change** using `.solidify/templates/remediation-plan-template.md`:
   - Check ID(s), wave/priority, and estimated effort (`S` / `M` / `L`).
   - Affected files/modules and exact approach (prefer minimal, idiomatic patterns over new frameworks).
   - Required dependencies, infrastructure, or environment variables (names only, never values).
   - Migration, backward-compatibility, and breaking-change risks (cookies, API contracts, DB schema, existing password hashes).
   - Feature flag / staged rollout notes and exact rollback trigger & steps.
   - Concrete verification metric or test criterion (not just "verify it works").
5. **Save** the blueprint to `.solidify/plans/remediation-plan.md`.
6. **Present a concise executive summary** covering wave counts, new dependencies/infra required, key architectural trade-offs or decisions needing approval, and ask the user to confirm before proceeding.

## Guardrails
- Do not modify application source code, dependencies, or `.solidify/checklists/production-readiness.md` during planning.
- Keep scope tied directly to evidenced audit findings — avoid speculative rewrites or unrelated refactors.
- Surface breaking changes (e.g., cookie attribute tightening, auth middleware changes, pagination caps, schema migrations) prominently.

## Next Step
After approval, recommend running `/solidify.tasks` to break the plan into ordered `H###` hardening tasks.

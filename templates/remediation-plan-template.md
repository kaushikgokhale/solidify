# Remediation Plan — [PROJECT_NAME]

> Generated from `.solidify/audits/` and constrained by `.solidify/memory/standards.md`.

## Priority Strategy
- **Wave 0 (P0 Launch Blockers):** Security criticals (`SEC-01`–`SEC-06`), idempotency (`SCALE-06`), backups (`REL-01`), integration tests (`REL-05`).
- **Wave 1 (P1 Stability & Speed):** Pagination, N+1 fixes, caching, timeouts, structured logs, statelessness, queues, circuit breakers, rollbacks.
- **Wave 2 (P2 Observability, UX & Craft):** OpenTelemetry, p95 alerts, Brotli, WebP, lazy-loading, skeletons, empty states, transitions, and optional Design Polish.

## Proposed Changes by Pillar

### Fast
- Check IDs:
- Affected files/modules:
- Dependencies / packages:
- Verification metric:

### Look Good (UX)
- Check IDs:
- Affected files/modules:
- Verification method:

### Secure
- Check IDs:
- Affected files/modules:
- Migration / compatibility notes:
- Verification test:

### Scalable
- Check IDs:
- Affected files/modules:
- Infra / env changes:
- Verification test:

### Reliable
- Check IDs:
- Affected files/modules:
- Runbook / CI updates:
- Verification drill:

### Design Polish (Optional)
- Check IDs:
- Affected tokens/components:
- Accessibility check (`prefers-reduced-motion`, contrast, focus):

## Rollout & Risk Mitigation
- Backward compatibility notes (DB migrations, cookies, API contracts):
- Feature flags / staged rollout plan:
- Rollback trigger & command:

## Next Action
Run `/solidify.tasks` to break this plan into dependency-ordered hardening tasks.

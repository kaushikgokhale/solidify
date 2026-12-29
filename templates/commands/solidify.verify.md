---
description: "Re-audit, run tests/scans, and verify all hardening fixes against production standards."
---

# /solidify.verify

Confirm that completed hardening work actually holds up under tests, static scans, and SLO targets.

## Instructions
1. Run `solidify audit . --output .solidify/audits/verify-heuristic.md` and compare scores/findings against the baseline audit.
2. Run `solidify validate .` to inspect checklist completion and workspace warnings.
3. Execute the project's full test suite, type checker, linter, and build commands (e.g., `pytest`, `npm test`, `npm run build`, `ruff`).
4. Verify key runtime guarantees where possible:
   - Security: auth `401`/`403`, rate-limit `429`, cookie flags, parameterized SQL, zero leaked secrets.
   - Performance: pagination bounds, compression header (`br`), query count / cache behavior, lazy images / WebP.
   - Reliability: explicit HTTP timeouts, structured log format, `/health` & `/ready` endpoints, rollback dry-run.
   - UX & Polish: skeleton/empty/responsive/reduced-motion/`:focus-visible` states.
5. Report every remaining gap honestly — do not mark unverified items complete.
6. When all launch-critical gates pass, recommend `/solidify.ship`.

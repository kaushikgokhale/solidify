---
description: "Break the remediation plan into a dependency-ordered, executable hardening task checklist."
---

# /solidify.tasks

Convert `.solidify/plans/remediation-plan.md` into granular, dependency-ordered tasks in `.solidify/plans/tasks.md` ready for `/solidify.harden`.

## Inputs & Prerequisites
- Read `.solidify/config.json` (respect `include_polish`).
- Read `.solidify/plans/remediation-plan.md` and `.solidify/templates/tasks-template.md`.
- If `.solidify/plans/tasks.md` already exists with completed `- [x]` items, preserve completed history and add/update only remaining tasks rather than wiping progress.
- If `.solidify/plans/remediation-plan.md` does not exist yet, stop and recommend running `/solidify.plan` first.

## Instructions
1. **Map every planned change to tasks** with strict traceability:
   - Every non-waived planned item must map to at least one `H###` task.
   - Do not invent tasks for `N/A` or `WAIVED` checks, or for `POLISH-*` when `include_polish` is `false`.
   - Include separate tasks for required infrastructure/CI/env-var/runbook updates and automated tests where meaningful.
2. **Use the exact task format** from `.solidify/templates/tasks-template.md`:
   - `- [ ] H### [P0|P1|P2] [CHECK-ID] Short action — exact target file(s) — verification command/criterion`
   - Add optional `[P]` after `[CHECK-ID]` when a task is safe to run in parallel with adjacent tasks (no shared files or dependencies).
   - Add `(depends on H###)` when a task must wait for an earlier foundation task (e.g., Redis client before caching/rate-limiting, DB migration before code switch, integration test harness before route refactors).
3. **Organize into clear phases** matching the plan:
   - **Phase 1: Wave 0 — P0 Launch Blockers** (security criticals, idempotency, backups, critical-flow tests, human secret-rotation callout if applicable).
   - **Phase 2: Wave 1 — P1 Reliability, Performance & Scale**
   - **Phase 3: Wave 2 — P2 Efficiency, Observability & UX Resilience**
   - **Phase 4: Optional Design Polish** (omit if `include_polish` is `false`).
4. **Right-size every task:**
   - Keep each task small enough to implement, test, and commit independently (avoid catch-all tasks like "add RBAC across all routes" — split by router/module/resource group).
   - Name exact target file paths (or glob/module if new files will be created, marking them as `(new)`).
   - Give a concrete verification criterion or runnable command (e.g., `pytest tests/test_auth.py -k rbac asserts 401/403`, `curl -I` checks `Content-Encoding: br`, query count `<= 2`).
5. **Save** to `.solidify/plans/tasks.md` with a brief top summary of task counts per phase, parallelizable tracks, and any tasks requiring manual/external action (e.g., secret rotation, cloud console, DNS/CDN).

## Guardrails
- Do not modify application source code or `.solidify/checklists/production-readiness.md` during this command.
- Keep `H###` IDs unique and monotonically numbered (when updating an existing file, continue after the highest existing ID).
- Never embed raw secret values in task descriptions.

## Next Step
Recommend running `/solidify.harden` (or `/solidify.harden H001` / `/solidify.harden P0` to start with Wave 0 blockers).

---
description: "Systematically execute hardening tasks from `.solidify/plans/tasks.md` with tests and checklist tracking."
---

# /solidify.harden

Implement the hardening tasks in `.solidify/plans/tasks.md` incrementally, with regression tests and accurate checklist updates.

## Arguments & Scope
- Accepts optional scope: task ID(s) (`H001`, `H001-H004`), wave (`P0`, `Wave 0`, `P1`, `P2`), or pillar (`secure`, `fast`, `ux`, `scale`, `reliable`, `polish`).
- With no argument, work through unchecked tasks in phase order: Wave 0 (`P0`) first, then `P1`, then `P2`, then optional Design Polish.

## Pre-Flight
1. Read `.solidify/memory/standards.md`, `.solidify/memory/architecture.md`, `.solidify/memory/decisions.md`, and `.solidify/plans/tasks.md` (plus `.solidify/plans/remediation-plan.md` for design/rollback context).
2. If `.solidify/plans/tasks.md` is missing, stop and recommend `/solidify.tasks` (or a targeted pillar command like `/solidify.secure`).
3. Note any pre-existing uncommitted changes or failing tests before making edits so regressions can be distinguished cleanly.

## Per-Task Execution Loop
For each task in scope:
1. **Inspect first:** read the target files and their adjacent tests/middleware/helpers to match repo conventions, libraries, and error-handling patterns. Respect any `(depends on H###)` prerequisites.
2. **Implement minimally:** make the smallest idiomatic change that fully addresses the task and satisfies `.solidify/memory/standards.md`. Do not refactor unrelated code.
3. **Add or update tests:** write automated tests that prove the flaw is fixed and cover negative/edge cases (e.g., `401`/`403`/`429`, duplicate `Idempotency-Key`, invalid SQL input, timeout error, cache miss/invalidation, rollback on failed optimistic update).
4. **Verify:** run the task's verification command plus relevant unit/integration tests, linter, and typechecker/build for the touched modules.
5. **Track progress accurately:**
   - Mark the task `- [x]` in `.solidify/plans/tasks.md` **only after** its verification passes (leave a short note if blocked or partial).
   - Mark the corresponding `- [ ] **CHECK-ID**` line as `- [x] **CHECK-ID**` in `.solidify/checklists/production-readiness.md` **only when every task for that check ID is verified complete**. Preserve the exact `- [x] **CHECK-ID**` formatting so `solidify validate` parses it cleanly.
   - Record significant architectural trade-offs or newly discovered waivers in `.solidify/memory/decisions.md` (and update `.solidify/memory/architecture.md` if you add Redis, queues, or new infra).
6. **Handle blockers honestly:** if a task requires external infrastructure, credentials, cloud console access, a destructive DB migration, or secret rotation that you cannot complete, stop on that task, leave it unchecked, document the exact manual action needed, and continue with independent tasks if safe.

## Guardrails
- Never commit or echo secret values, tokens, or credentials. If you find an exposed secret, flag it for immediate **rotation**.
- Never weaken assertions, skip/delete failing tests, or silence linters/type checks to make a task pass.
- Do not change production DB schemas destructively without expand-contract safety and user confirmation.
- Do not force-push, deploy, or alter unrelated git history.

## Output & Next Step
Provide a concise summary table covering:
- Completed `H###` tasks (with changed files and exact test/lint results)
- Newly checked `CHECK-ID` items in `production-readiness.md`
- Blocked/remaining tasks and manual follow-ups required (e.g., secret rotation, env vars to set in hosting)

Then recommend `/solidify.verify` (or `/solidify.harden` with the next wave/scope if tasks remain).

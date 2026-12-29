---
description: "Break the remediation plan into an ordered, actionable hardening task checklist."
---

# /solidify.tasks

Convert `.solidify/plans/remediation-plan.md` into dependency-ordered executable tasks.

## Instructions
1. Read `.solidify/plans/remediation-plan.md` and `.solidify/templates/tasks-template.md`.
2. Generate granular tasks (`H001`, `H002`, …) ordered by priority and dependency:
   - Format: `- [ ] H### [P0|P1|P2] [CHECK-ID] Action — exact target file(s) — verification command/criterion`
3. Keep each task small enough to implement, test, and commit independently.
4. Flag parallelizable tasks clearly (e.g., independent frontend UX fixes vs backend security middleware).
5. Save to `.solidify/plans/tasks.md` and recommend running `/solidify.harden` next.

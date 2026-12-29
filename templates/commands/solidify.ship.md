---
description: "Run the final go-live release gate, confirm rollback readiness, and generate a release record."
---

# /solidify.ship

Perform the final pre-production release gate before shipping to real users and write the release record to `.solidify/audits/release-record.md`.

## Arguments & Safety
- Optional argument: target release version/tag (e.g., `/solidify.ship v1.0.0`).
- **Never** deploy to production, push tags, run production migrations, or send external announcements without explicit user confirmation. This command produces the gate decision and release record.

## Instructions
1. **Run automated readiness gates** (if CLI is available):
   - Read `.solidify/config.json` (`include_polish`) and `.solidify/memory/standards.md`.
   - Run `solidify validate . --strict` and inspect errors, warnings (unfilled `[PROJECT_NAME]`/`TBD` placeholders), and checklist completion.
   - Run `solidify audit . --fail-on fail` (add `--no-polish` if `include_polish` is `false`) and confirm zero unresolved `fail` findings on core checks.
   - Confirm all launch-critical blockers are verified (`- [x]` with evidence) or explicitly documented: `SEC-01`–`SEC-06`, `SCALE-06`, `REL-01`, `REL-05` (and any P0 items marked in `.solidify/memory/standards.md`).
2. **Audit exceptions & expiry dates:**
   - Review `.solidify/memory/standards.md` Section 6 ("Out of Scope / Explicit Exceptions") and `.solidify/memory/decisions.md` ("Active Risk Waivers").
   - Flag any exception that is **missing an owner**, **missing an expiry date**, or **already expired** as a gate issue.
3. **Verify release & operational prerequisites:**
   - **Source & CI:** clean git status, identified commit SHA / branch / proposed version tag, and green CI pipeline (tests, lint, typecheck, build) on that exact commit.
   - **Secrets & Config:** production env vars and secrets provisioned in secret manager (never committed); any previously leaked keys confirmed **rotated**.
   - **Database & Backups:** migrations reviewed as backward-compatible (expand-contract) or reversible; automated backup schedule active and most recent restore drill date recorded.
   - **Observability & Alerts:** dashboards (`p95`/`p99` latency, `5xx` error rate, saturation/queue depth) and alert routing active; error tracking verified.
   - **Rollback Readiness:** explicit rollback trigger thresholds (e.g., `5xx > 1%` for 5m, `p95 > 1.5s`, failed `/ready` probe), exact tested rollback command/pipeline step, and named on-call owner.
   - **Traffic Strategy (when applicable):** canary/staged rollout or feature-flag plan for risky changes.
4. **Generate the release record:**
   - Fill out `.solidify/templates/release-notes-template.md` completely (no empty `<...>` placeholders left unaddressed — mark unavailable evidence explicitly as `PENDING` or `N/A` with reason).
   - Include the release version, date, commit SHA, audit score/grade, checklist completion, verification evidence, exceptions, rollback plan, and final verdict.
   - Save to `.solidify/audits/release-record.md`.
5. **Deliver an unambiguous verdict:**
   - **GO:** zero open P0/critical blockers, green CI & strict checks, backups/restore & rollback ready, zero expired exceptions.
   - **GO WITH EXCEPTIONS:** zero unapproved P0 blockers; only explicitly documented, non-expired, owner-signed exceptions remain (list them clearly).
   - **NO-GO:** any open P0 blocker, unrotated leaked secret, failing CI/tests, missing rollback plan, or missing backup/restore readiness. List every blocker with the exact `/solidify.*` command or manual action needed to clear it.

## Guardrails
- Never force a **GO** verdict when P0 blockers remain open or critical checks were not verified.
- Never paste secret values or production credentials into `release-record.md` or chat.
- Always require explicit human confirmation before executing any release/deploy/tag action.

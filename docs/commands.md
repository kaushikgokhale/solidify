# Command Reference

## Terminal CLI (`solidify`)

- `solidify init [PROJECT_NAME] [--here] [--ai claude,copilot,...|all] [--script sh|ps|py] [--no-polish] [--force] [--dry-run]`
  Bootstrap `.solidify/` workspace and install `/solidify.*` commands for selected AI coding agents.
- `solidify check [PATH]`
  Inspect Python version, bundled assets, and detected AI coding agents.
- `solidify audit [PATH] [--pillar KEY] [--no-polish] [--output FILE] [--json] [--fail-on fail|warn]`
  Run a fast heuristic static scan across the codebase and produce a scorecard and findings report.
- `solidify validate [PATH] [--strict]`
  Verify `.solidify/` structure, `config.json`, `memory/` (`standards.md`, `architecture.md`, `decisions.md`), and checklist completion per pillar.
- `solidify status [PATH]`
  Alias for quick checklist progress reporting.
- `solidify list [--pillar KEY] [--json]`
  Display the full checks catalog.
- `solidify workflows`
  List bundled YAML Spec-to-Production pipelines.
- `solidify version`
  Print the installed CLI version.

## Agent Slash Commands (`/solidify.*`)

Run these inside your AI coding agent chat:

1. `/solidify.standards` — Fill out `.solidify/memory/` (`standards.md`, `architecture.md`, `decisions.md`) with SLOs & launch bar.
2. `/solidify.audit [pillar]` — Evidence-backed code audit across all 6 pillars or one pillar.
3. `/solidify.plan` — Prioritized Wave 0 / 1 / 2 remediation plan.
4. `/solidify.tasks` — Ordered `H###` hardening tasks.
5. `/solidify.harden` — Execute tasks with tests and checklist tracking.
6. `/solidify.verify` — Re-audit, run tests/lint/build, and check readiness gates.
7. `/solidify.ship` — Final GO / NO-GO gate and release record.

Focused pillar commands:
- `/solidify.fast`
- `/solidify.ux`
- `/solidify.secure`
- `/solidify.scale`
- `/solidify.reliable`
- `/solidify.polish`

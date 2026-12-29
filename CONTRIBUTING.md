# Contributing to Solidify

Thank you for helping make production readiness repeatable for AI-assisted and spec-driven engineering!

## Ways to Contribute
- **Add or refine checks:** Propose practical production checks via the Check Proposal issue template.
- **Improve heuristics:** Sharpen regex/file checks in `src/solidify_cli/auditor.py` to cut false positives and catch real bugs.
- **Add agent integrations:** Register new coding agents in `src/solidify_cli/agents.py`.
- **Add workflows or templates:** Share opinionated YAML pipelines in `workflows/` or stack-specific guides in `docs/`.

## Local Setup
```bash
uv sync --extra dev
uv run pytest
uv run ruff check src tests
```

## Style & PR Guidelines
- Keep changes focused and include tests for CLI, scaffold, auditor, or validator behavior.
- Keep `src/solidify_cli/checks.py`, `templates/checklist-template.md`, and `docs/pillars.md` in sync whenever a check is added or renamed.
- Never include real secrets in test fixtures — use obvious synthetic placeholders only.

# Changelog

All notable changes to Solidify will be documented in this file.

## [0.1.0] - 2026-12-29

### Added
- Initial open-source release of **Solidify** (`solidify-cli`), inspired by `github/spec-kit`.
- Declarative catalog of **6 pillars and 40 checks**:
  - Make It Fast (`FAST-01`–`FAST-07`)
  - Make It Look Good (`UX-01`–`UX-06`)
  - Make It Secure (`SEC-01`–`SEC-06`)
  - Make It Scalable (`SCALE-01`–`SCALE-06`)
  - Make It Reliable (`REL-01`–`REL-07`)
  - Make It Polished (`POLISH-01`–`POLISH-08`, optional)
- CLI commands: `init`, `check`, `audit`, `validate`, `status`, `list`, `workflows`, `version`.
- Fast local heuristic static auditor with Markdown/JSON output and CI `--fail-on` exit codes.
- Multi-agent scaffolding for Claude Code, GitHub Copilot, Cursor, Gemini CLI, OpenAI Codex CLI, Windsurf, Antigravity, and Generic workspaces.
- 13 `/solidify.*` slash-command prompts, 6 reusable markdown templates, 4 YAML workflows, and PowerShell/Bash/Python helper scripts.
- GitHub Actions CI workflow (Ubuntu + Windows, Python 3.10/3.12/3.13) and automated test suite.

# Changelog

All notable changes to Solidify will be documented in this file.

## [1.0.3] - 2026-12-30

### Changed
- Added PyPI badge and updated `README.md` Quick Start install commands to install `solidify-cli` directly from PyPI (`uv tool install`, `uvx --from solidify-cli`, and `pip install`).

## [1.0.2] - 2026-12-29

### Fixed
- Converted relative image paths and documentation links in `README.md` to absolute URLs so logos, agent icons, and links render properly on PyPI (using `raw.githubusercontent.com` for PNGs and `cdn.jsdelivr.net` for SVGs so browsers receive `image/svg+xml`).

## [1.0.1] - 2026-12-29

### Changed
- Updated repository URLs across `README.md`, `SECURITY.md`, `pyproject.toml`, and setup scripts.
- Updated `LICENSE` copyright holder and package author metadata.
- Streamlined the bottom section of `README.md`.

## [1.0.0] - 2026-12-29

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
- Fast local heuristic static auditor with project profile detection (e.g. `static-spa`), Markdown/JSON output, and CI `--fail-on` exit codes.
- Persistent `.solidify/memory/` workspace (`standards.md`, `architecture.md`, `decisions.md`) for cross-session hardening context.
- Multi-agent scaffolding for Claude Code, GitHub Copilot, Grok Build (Cursor legacy), Gemini CLI, OpenAI Codex CLI, Antigravity, and Generic workspaces.
- 13 `/solidify.*` slash-command prompts, 8 reusable markdown templates, 4 YAML workflows, and PowerShell/Bash/Python helper scripts.
- GitHub Actions CI workflow (Ubuntu + Windows, Python 3.10/3.12/3.13) and automated test suite.
- Community health files (`CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`).

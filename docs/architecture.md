# Architecture

## Relationship to `github/spec-kit`

Solidify is designed as the production-hardening companion to Spec Kit:

```text
Spec Kit (build the feature):
  /speckit.constitution → /speckit.specify → /speckit.plan → /speckit.tasks → /speckit.implement

Solidify (ship to production):
  /solidify.standards → /solidify.audit → /solidify.plan → /solidify.tasks → /solidify.harden → /solidify.verify → /solidify.ship
```

Both tools share the same core philosophy:
- **Version-controlled markdown artifacts** inside a dot-folder (`.specify/` vs `.solidify/`).
- **Agent-agnostic slash commands** generated for Claude Code, GitHub Copilot, Grok Build (Cursor), Gemini CLI, Codex, Antigravity, or generic repos.
- **Small Python CLI packaged with `uv`** so teams can run it cross-platform with zero compilation step.

## Python vs Rust Rationale

We evaluated Python vs Rust for `solidify-cli`:

| Factor | Python (`uv` / `typer`) | Rust (`cargo` / `clap`) |
| :--- | :--- | :--- |
| Parity with `github/spec-kit` | Exact (`uvx --from git+...`) | Different install story (binary releases / cargo) |
| Contributor accessibility | Very high (CLI + Markdown templates) | Higher barrier for prompt/workflow contributors |
| Runtime performance | Instant for scaffolding & typical repos (ms) | Fastest for huge monorepos / AST parsing |
| Distribution | Pure Python wheel, works on Win/macOS/Linux | Requires cross-compiled release binaries |
| Current fit | **Best fit for v0.x** | Good future option for a dedicated AST scanner |

If `solidify audit` later grows into a tree-sitter / AST-based static analysis engine targeting 100k+ file monorepos, that scanner can be added as an optional Rust binary (or PyO3 module) without changing `.solidify/`, the templates, or the agent commands.

## Package Structure

- `src/solidify_cli/checks.py` — single source of truth for the 6 pillars and all checks.
- `src/solidify_cli/agents.py` — agent directory layouts, detection, and frontmatter adapters.
- `src/solidify_cli/scaffold.py` — `.solidify/` workspace bootstrapping and bundled asset resolution.
- `src/solidify_cli/auditor.py` — fast local heuristic scanner, scoring, and Markdown/JSON rendering.
- `src/solidify_cli/validator.py` — checklist parser and `.solidify/` health validation.
- `src/solidify_cli/main.py` — Typer CLI entry point.
- `templates/` — reusable markdown artifacts and 13 `/solidify.*` agent commands.
- `workflows/` — YAML Spec-to-Production pipelines.
- `scripts/` — cross-platform Bash, PowerShell, and Python helpers.

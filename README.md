<div align="center">
    <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kaushikgokhale/solidify/main/media/solidify-logo-white.png"/>
        <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kaushikgokhale/solidify/main/media/solidify-logo-black.png"/>
        <img src="https://raw.githubusercontent.com/kaushikgokhale/solidify/main/media/solidify-logo-black.png" alt="Solidify" width="400"/>
    </picture>
    <h3><em>Spec Kit gets you building. Solidify gets you to production.</em></h3>
</div>

<p align="center">
    <a href="https://pypi.org/project/solidify-cli/"><img src="https://img.shields.io/pypi/v/solidify-cli.svg" alt="PyPI"/></a>
    <a href="https://github.com/kaushikgokhale/solidify/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT"/></a>
    <a href="https://github.com/kaushikgokhale/solidify/blob/main/pyproject.toml"><img src="https://img.shields.io/badge/Python-3.10+-3776AB.svg" alt="Python 3.10+"/></a>
</p>

An open-source, command-driven toolkit to audit, harden, polish, and ship AI-generated and spec-driven codebases - inspired by [`github/spec-kit`](https://github.com/github/spec-kit).

---

## Why Solidify?

AI coding agents and Spec-Driven Development (SDD) make it remarkably fast to go from an idea to a working prototype. **Shipping that prototype to real users is where apps fail:** leaked API keys, N+1 queries, missing pagination, no rate limits, no backups, infinite HTTP timeouts, missing empty states, and ad-hoc deploys.

Solidify turns production readiness into the same structured, repeatable workflow as Spec Kit:

```text
Spec Kit:   constitution → specify → plan → tasks → implement
Solidify:   standards → audit → plan → tasks → harden → verify → ship
```

---

## The 6 Pillars

| Pillar | Slash Command | Checks | Focus |
| :--- | :--- | :---: | :--- |
| **1. Make It Fast** | `/solidify.fast` | 7 | Redis caching, debounce search, lazy-load images, WebP, pagination, N+1 queries, Brotli |
| **2. Make It Look Good** | `/solidify.ux` | 6 | Skeleton loaders, optimistic UI, layout shifts (CLS), responsive layouts, empty states, page transitions |
| **3. Make It Secure** | `/solidify.secure` | 6 | Argon2id hashing, server-side API keys, RBAC roles, SQL injection prevention, rate limiting, secure cookies |
| **4. Make It Scalable** | `/solidify.scale` | 6 | Horizontal scaling, background queues, stateless servers, load balancing, circuit breakers, idempotency keys |
| **5. Make It Reliable** | `/solidify.reliable` | 7 | Automated backups, structured JSON logs, OpenTelemetry tracing, API timeouts, integration tests, auto rollbacks, p95 latency |
| **6. Make It Polished** *(optional)* | `/solidify.polish` | 8 | Visual hierarchy, 12-column grid, 3-step type scale, one accent color, hero depth/WebGL, staggered reveal, scroll-linked motion, micro-interactions |

See the full checks reference in [docs/pillars.md](https://github.com/kaushikgokhale/solidify/blob/main/docs/pillars.md).

---

## Quick Start

### Install from PyPI

```bash
# Install globally with uv (recommended)
uv tool install solidify-cli

# Or run directly without installing
uvx --from solidify-cli solidify init --here --ai claude

# Or install with pip
pip install solidify-cli
```

### Bootstrap a project

```bash
# Check environment & detected AI coding agents
solidify check

# Initialize in an existing repo (supports multiple comma-separated agents)
solidify init --here --ai claude
solidify init --here --ai claude,copilot,grok,gemini,antigravity

# Preview without writing files
solidify init --here --ai all --dry-run

# Skip optional Design Polish pillar
solidify init --here --ai claude --no-polish
```

### Run the local heuristic audit & checklist validator

```bash
# Scan codebase across all pillars and write a Markdown report
solidify audit . --output .solidify/audits/audit-report.md

# Scope to one pillar and fail CI on critical issues
solidify audit . --pillar secure --fail-on fail

# Emit machine-readable JSON
solidify audit . --json

# Check `.solidify/` workspace health and checklist progress
solidify validate .
solidify status .

# Browse all checks or bundled YAML workflows
solidify list
solidify workflows
```

---

## Agent Slash Commands

Once initialized, invoke these directly inside your AI coding agent chat:

| Step | Command | Purpose |
| :---: | :--- | :--- |
| 1 | `/solidify.standards` | Define SLOs, security bar, architecture & waivers in `.solidify/memory/` |
| 2 | `/solidify.audit` | Audit the codebase against all 6 pillars with `file:line` evidence |
| 3 | `/solidify.plan` | Build a Wave 0 / 1 / 2 remediation plan |
| 4 | `/solidify.tasks` | Break the plan into dependency-ordered `H###` hardening tasks |
| 5 | `/solidify.harden` | Implement fixes incrementally with regression tests |
| 6 | `/solidify.verify` | Re-audit, run tests/lint/build, and validate checklist progress |
| 7 | `/solidify.ship` | Run the final GO / NO-GO gate and generate the release record |

Targeted pillar commands can be run anytime:
`/solidify.fast` · `/solidify.ux` · `/solidify.secure` · `/solidify.scale` · `/solidify.reliable` · `/solidify.polish`

---

## Supported AI Agents

| Agent | `--ai` Flag | Installed Location |
| :--- | :--- | :--- |
| <img src="https://cdn.jsdelivr.net/gh/kaushikgokhale/solidify@main/media/agents/claude-code.svg" alt="Claude Code" width="22" height="22" align="absmiddle"/>&nbsp;&nbsp;Claude Code | `claude` | `.claude/commands/` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.jsdelivr.net/gh/kaushikgokhale/solidify@main/media/agents/github-copilot-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="https://cdn.jsdelivr.net/gh/kaushikgokhale/solidify@main/media/agents/github-copilot-light.svg"/><img src="https://cdn.jsdelivr.net/gh/kaushikgokhale/solidify@main/media/agents/github-copilot-light.svg" alt="GitHub Copilot" width="22" height="22" align="absmiddle"/></picture>&nbsp;&nbsp;GitHub Copilot | `copilot` | `.github/prompts/*.prompt.md` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.jsdelivr.net/gh/kaushikgokhale/solidify@main/media/agents/cursor-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="https://cdn.jsdelivr.net/gh/kaushikgokhale/solidify@main/media/agents/cursor-light.svg"/><img src="https://cdn.jsdelivr.net/gh/kaushikgokhale/solidify@main/media/agents/cursor-light.svg" alt="Grok Build (Cursor)" width="22" height="22" align="absmiddle"/></picture>&nbsp;&nbsp;Grok Build (Cursor) | `grok` or `cursor` | `.grok/commands/` or `.cursor/commands/` |
| <img src="https://cdn.jsdelivr.net/gh/kaushikgokhale/solidify@main/media/agents/gemini.svg" alt="Gemini CLI" width="22" height="22" align="absmiddle"/>&nbsp;&nbsp;Gemini CLI | `gemini` | `.gemini/commands/` |
| <img src="https://cdn.jsdelivr.net/gh/kaushikgokhale/solidify@main/media/agents/codex.svg" alt="OpenAI Codex CLI" width="22" height="22" align="absmiddle"/>&nbsp;&nbsp;OpenAI Codex CLI | `codex` | `.codex/prompts/` |
| <img src="https://cdn.jsdelivr.net/gh/kaushikgokhale/solidify@main/media/agents/antigravity.svg" alt="Antigravity" width="22" height="22" align="absmiddle"/>&nbsp;&nbsp;Antigravity | `antigravity` | `.agents/workflows/` |
| Generic | `generic` | `.solidify/commands/` |

Use `--ai all` to install for every supported agent at once, or `--ai claude,grok` for a subset.

---

## Bundled Workflows

| Workflow ID | File | Purpose |
| :--- | :--- | :--- |
| `full-production` | [workflows/full-production.yml](https://github.com/kaushikgokhale/solidify/blob/main/workflows/full-production.yml) | Complete Spec-to-Production pipeline (all 6 pillars) |
| `mvp-launch` | [workflows/mvp-launch.yml](https://github.com/kaushikgokhale/solidify/blob/main/workflows/mvp-launch.yml) | Fast pre-launch safety net (P0 security, reliability, core speed) |
| `security-sprint` | [workflows/security-sprint.yml](https://github.com/kaushikgokhale/solidify/blob/main/workflows/security-sprint.yml) | Focused `SEC-01`–`SEC-06` hardening pass |
| `polish-sprint` | [workflows/polish-sprint.yml](https://github.com/kaushikgokhale/solidify/blob/main/workflows/polish-sprint.yml) | UX resilience + visual craft & motion pass |

---

## Project Layout (`.solidify/`)

Initializing a repository creates:

```text
.solidify/
├── config.json                        # Solidify version, agents, script flavor, pillars
├── memory/
│   ├── standards.md                   # Production SLOs & non-negotiables (like constitution.md)
│   ├── architecture.md                # Stack, DB, cache, queue & deployment topology
│   └── decisions.md                   # Cross-session hardening decisions & risk waivers
├── audits/                            # Heuristic & agent audit reports + release record
├── plans/                             # Remediation blueprint & ordered H### tasks
├── checklists/
│   └── production-readiness.md        # live go-live checklist
├── templates/                         # Reusable markdown templates
├── workflows/                         # YAML workflow pipelines
└── scripts/                           # Helper scripts (ps1/sh + python)
```

---

## Contribution

Made with ❤️ by [Kaushik Gokhale](https://www.linkedin.com/in/kaushikgokhale)

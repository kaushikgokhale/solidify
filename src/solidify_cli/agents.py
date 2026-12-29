"""AI coding agent integration definitions for Solidify."""

from __future__ import annotations

import shutil
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AgentIntegration:
    key: str
    name: str
    commands_dir: str
    extension: str
    cli_binary: str | None = None
    invocation_prefix: str = "/"
    frontmatter_style: str = "markdown"


AGENTS: dict[str, AgentIntegration] = {
    "claude": AgentIntegration(
        key="claude",
        name="Claude Code",
        commands_dir=".claude/commands",
        extension=".md",
        cli_binary="claude",
        invocation_prefix="/",
        frontmatter_style="claude",
    ),
    "copilot": AgentIntegration(
        key="copilot",
        name="GitHub Copilot",
        commands_dir=".github/prompts",
        extension=".prompt.md",
        cli_binary=None,
        invocation_prefix="/",
        frontmatter_style="copilot",
    ),
    "cursor": AgentIntegration(
        key="cursor",
        name="Cursor",
        commands_dir=".cursor/commands",
        extension=".md",
        cli_binary="cursor",
        invocation_prefix="/",
        frontmatter_style="markdown",
    ),
    "gemini": AgentIntegration(
        key="gemini",
        name="Gemini CLI",
        commands_dir=".gemini/commands",
        extension=".md",
        cli_binary="gemini",
        invocation_prefix="/",
        frontmatter_style="markdown",
    ),
    "codex": AgentIntegration(
        key="codex",
        name="OpenAI Codex CLI",
        commands_dir=".codex/prompts",
        extension=".md",
        cli_binary="codex",
        invocation_prefix="/",
        frontmatter_style="markdown",
    ),
    "windsurf": AgentIntegration(
        key="windsurf",
        name="Windsurf",
        commands_dir=".windsurf/workflows",
        extension=".md",
        cli_binary="windsurf",
        invocation_prefix="/",
        frontmatter_style="windsurf",
    ),
    "antigravity": AgentIntegration(
        key="antigravity",
        name="Antigravity",
        commands_dir=".agents/workflows",
        extension=".md",
        cli_binary="agy",
        invocation_prefix="/",
        frontmatter_style="windsurf",
    ),
    "generic": AgentIntegration(
        key="generic",
        name="Generic (`.solidify/commands`)",
        commands_dir=".solidify/commands",
        extension=".md",
        cli_binary=None,
        invocation_prefix="/",
        frontmatter_style="markdown",
    ),
}


def detect_agents(project_root: Path | None = None) -> list[tuple[AgentIntegration, bool, str]]:
    """Detect available agent CLIs or existing workspace folders."""
    results: list[tuple[AgentIntegration, bool, str]] = []
    root = project_root or Path.cwd()
    for agent in AGENTS.values():
        if agent.key == "generic":
            continue
        found_binary = bool(agent.cli_binary and shutil.which(agent.cli_binary))
        top_dir = Path(agent.commands_dir).parts[0]
        found_dir = (root / top_dir).exists()
        if found_binary and found_dir:
            reason = f"CLI `{agent.cli_binary}` + `{top_dir}/`"
        elif found_binary:
            reason = f"CLI `{agent.cli_binary}`"
        elif found_dir:
            reason = f"folder `{top_dir}/`"
        else:
            reason = "not detected"
        results.append((agent, found_binary or found_dir, reason))
    return results


def render_command_content(raw_markdown: str, agent: AgentIntegration, command_name: str) -> str:
    """Adapt a canonical command markdown file to the target agent's frontmatter style."""
    if raw_markdown.startswith("---\n"):
        parts = raw_markdown.split("---\n", 2)
        if len(parts) == 3:
            frontmatter, body = parts[1], parts[2].lstrip("\n")
        else:
            frontmatter, body = "", raw_markdown
    else:
        frontmatter, body = "", raw_markdown

    description = f"Solidify command: {command_name}"
    for line in frontmatter.splitlines():
        if line.strip().startswith("description:"):
            description = line.split(":", 1)[1].strip().strip('"').strip("'")
            break

    if agent.frontmatter_style == "copilot":
        header = f'---\nmode: agent\ndescription: "{description}"\n---\n\n'
    elif agent.frontmatter_style == "windsurf":
        header = f'---\ndescription: "{description}"\n---\n\n'
    elif agent.frontmatter_style == "claude":
        header = f'---\ndescription: "{description}"\n---\n\n'
    else:
        header = f'---\ndescription: "{description}"\n---\n\n'

    return header + body

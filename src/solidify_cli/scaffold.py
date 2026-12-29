"""Scaffolding and asset discovery for Solidify workspaces."""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

from solidify_cli import __version__
from solidify_cli.agents import AGENTS, render_command_content

ScriptType = Literal["sh", "ps", "py"]


@dataclass
class InitResult:
    target_dir: Path
    agent_keys: list[str]
    script_type: str
    created_files: list[Path] = field(default_factory=list)
    skipped_files: list[Path] = field(default_factory=list)
    dry_run: bool = False


def get_assets_root() -> Path:
    """Resolve bundled templates/workflows/scripts both in editable and wheel installs."""
    bundled = Path(__file__).resolve().parent / "_assets"
    if (bundled / "templates").is_dir():
        return bundled
    repo_root = Path(__file__).resolve().parents[2]
    if (repo_root / "templates").is_dir():
        return repo_root
    raise FileNotFoundError(
        "Could not locate Solidify templates directory. Reinstall solidify-cli."
    )


def default_script_type() -> ScriptType:
    """Pick a platform-appropriate default script flavor."""
    return "ps" if sys.platform == "win32" else "sh"


def _write_if_allowed(
    dest: Path,
    content: str,
    *,
    force: bool,
    dry_run: bool,
    result: InitResult,
) -> None:
    if dest.exists() and not force:
        result.skipped_files.append(dest)
        return
    result.created_files.append(dest)
    if dry_run:
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding="utf-8")


def init_workspace(
    target_dir: Path,
    agent_keys: list[str],
    *,
    script_type: ScriptType | None = None,
    include_polish: bool = True,
    force: bool = False,
    dry_run: bool = False,
) -> InitResult:
    """Initialize `.solidify/` workspace and install agent slash commands."""
    for key in agent_keys:
        if key not in AGENTS:
            available = ", ".join(sorted(AGENTS))
            raise ValueError(f"Unknown agent `{key}`. Available: {available}")

    assets = get_assets_root()
    templates_dir = assets / "templates"
    commands_src_dir = templates_dir / "commands"
    workflows_dir = assets / "workflows"
    scripts_dir = assets / "scripts"
    chosen_script: ScriptType = script_type or default_script_type()

    resolved_target = target_dir.resolve()
    solidify_dir = resolved_target / ".solidify"

    result = InitResult(
        target_dir=resolved_target,
        agent_keys=list(agent_keys),
        script_type=chosen_script,
        dry_run=dry_run,
    )

    if not dry_run:
        for subdir in (
            "memory",
            "audits",
            "plans",
            "checklists",
            "templates",
            "workflows",
            "scripts",
        ):
            (solidify_dir / subdir).mkdir(parents=True, exist_ok=True)

    # Copy baseline templates
    for tpl in sorted(templates_dir.glob("*.md")):
        content = tpl.read_text(encoding="utf-8")
        _write_if_allowed(
            solidify_dir / "templates" / tpl.name,
            content,
            force=force,
            dry_run=dry_run,
            result=result,
        )

    # Seed persistent project memory files (Spec Kit `.specify/memory/` parity)
    for mem_name, tpl_name in (
        ("standards.md", "standards-template.md"),
        ("architecture.md", "architecture-template.md"),
        ("decisions.md", "decisions-template.md"),
    ):
        mem_content = (templates_dir / tpl_name).read_text(encoding="utf-8")
        _write_if_allowed(
            solidify_dir / "memory" / mem_name,
            mem_content,
            force=force,
            dry_run=dry_run,
            result=result,
        )

    # Seed working production-readiness checklist

    checklist_tpl = (templates_dir / "checklist-template.md").read_text(encoding="utf-8")
    _write_if_allowed(
        solidify_dir / "checklists" / "production-readiness.md",
        checklist_tpl,
        force=force,
        dry_run=dry_run,
        result=result,
    )

    # Copy workflows
    if workflows_dir.is_dir():
        for wf in sorted(workflows_dir.glob("*.yml")):
            _write_if_allowed(
                solidify_dir / "workflows" / wf.name,
                wf.read_text(encoding="utf-8"),
                force=force,
                dry_run=dry_run,
                result=result,
            )

    # Copy scripts for chosen flavor + python helpers
    script_subdirs = {"sh": ["bash", "python"], "ps": ["powershell", "python"], "py": ["python"]}
    for sub in script_subdirs[chosen_script]:
        src_sub = scripts_dir / sub
        if src_sub.is_dir():
            for script_file in sorted(src_sub.iterdir()):
                if script_file.is_file():
                    _write_if_allowed(
                        solidify_dir / "scripts" / script_file.name,
                        script_file.read_text(encoding="utf-8"),
                        force=force,
                        dry_run=dry_run,
                        result=result,
                    )

    # Install agent commands
    for key in agent_keys:
        agent = AGENTS[key]
        out_dir = resolved_target / agent.commands_dir
        for cmd_file in sorted(commands_src_dir.glob("*.md")):
            cmd_name = cmd_file.stem
            if not include_polish and cmd_name == "solidify.polish":
                continue
            rendered = render_command_content(
                cmd_file.read_text(encoding="utf-8"),
                agent,
                cmd_name,
            )
            dest = out_dir / f"{cmd_name}{agent.extension}"
            _write_if_allowed(dest, rendered, force=force, dry_run=dry_run, result=result)

    # Record config.json
    config = {
        "solidify_version": __version__,
        "initialized_at": datetime.now(timezone.utc).isoformat(),
        "agents": agent_keys,
        "script": chosen_script,
        "include_polish": include_polish,
        "pillars": ["fast", "ux", "secure", "scale", "reliable"]
        + (["polish"] if include_polish else []),
    }
    _write_if_allowed(
        solidify_dir / "config.json",
        json.dumps(config, indent=2) + "\n",
        force=force,
        dry_run=dry_run,
        result=result,
    )

    return result

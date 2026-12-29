"""Workspace and checklist validator for Solidify."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from solidify_cli.checks import CHECK_MAP, PILLARS

CHECKBOX_RE = re.compile(r"^\s*-\s+\[(?P<mark>[ xX])\]\s+\*\*(?P<id>[A-Z]+-\d{2})\*\*")


@dataclass
class ChecklistProgress:
    pillar: str
    done: int = 0
    total: int = 0


@dataclass
class ValidationReport:
    workspace: str
    initialized: bool
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    progress: list[ChecklistProgress] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return self.initialized and not self.errors

    @property
    def total_done(self) -> int:
        return sum(p.done for p in self.progress)

    @property
    def total_items(self) -> int:
        return sum(p.total for p in self.progress)


def validate_workspace(project_root: Path) -> ValidationReport:
    """Validate `.solidify/` structure, config, standards, and checklist progress."""
    resolved = project_root.resolve()
    solidify_dir = resolved / ".solidify"
    report = ValidationReport(workspace=str(resolved), initialized=solidify_dir.is_dir())

    if not solidify_dir.is_dir():
        report.errors.append("`.solidify/` directory not found. Run `solidify init --here`.")
        return report

    config_path = solidify_dir / "config.json"
    if not config_path.is_file():
        report.errors.append("Missing `.solidify/config.json`.")
    else:
        try:
            config = json.loads(config_path.read_text(encoding="utf-8"))
            if "agents" not in config or "solidify_version" not in config:
                report.warnings.append("`.solidify/config.json` is missing expected metadata fields.")
        except json.JSONDecodeError as exc:
            report.errors.append(f"Invalid JSON in `.solidify/config.json`: {exc}")

    memory_dir = solidify_dir / "memory"
    standards_path = memory_dir / "standards.md"
    if not standards_path.is_file():
        report.errors.append("Missing `.solidify/memory/standards.md`.")
    else:
        standards_text = standards_path.read_text(encoding="utf-8")
        if "[PROJECT_NAME]" in standards_text or "TBD" in standards_text:
            report.warnings.append(
                "`.solidify/memory/standards.md` still has unfilled placeholders (run `/solidify.standards`)."
            )

    architecture_path = memory_dir / "architecture.md"
    if not architecture_path.is_file():
        report.warnings.append("Missing `.solidify/memory/architecture.md`.")
    else:
        arch_text = architecture_path.read_text(encoding="utf-8")
        if "[PROJECT_NAME]" in arch_text or "TBD" in arch_text:
            report.warnings.append(
                "`.solidify/memory/architecture.md` still has unfilled placeholders (run `/solidify.standards`)."
            )

    decisions_path = memory_dir / "decisions.md"
    if not decisions_path.is_file():
        report.warnings.append("Missing `.solidify/memory/decisions.md`.")

    checklist_path = solidify_dir / "checklists" / "production-readiness.md"
    if not checklist_path.is_file():
        report.errors.append("Missing `.solidify/checklists/production-readiness.md`.")
        return report

    counts = {p.key: ChecklistProgress(pillar=p.key) for p in PILLARS}
    for line in checklist_path.read_text(encoding="utf-8").splitlines():
        match = CHECKBOX_RE.match(line)
        if not match:
            continue
        check_id = match.group("id")
        if check_id not in CHECK_MAP:
            report.warnings.append(f"Unknown check ID `{check_id}` in production checklist.")
            continue
        pillar_key = CHECK_MAP[check_id].pillar
        counts[pillar_key].total += 1
        if match.group("mark").lower() == "x":
            counts[pillar_key].done += 1

    report.progress = [counts[p.key] for p in PILLARS if counts[p.key].total > 0]
    if not report.progress:
        report.warnings.append("No checklist items parsed from `.solidify/checklists/production-readiness.md`.")

    return report

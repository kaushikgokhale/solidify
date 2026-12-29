"""Tests for Solidify workspace validation and checklist progress."""

from __future__ import annotations

from pathlib import Path

from solidify_cli.checks import CHECKS
from solidify_cli.scaffold import init_workspace
from solidify_cli.validator import validate_workspace


def test_validate_uninitialized_directory(tmp_path: Path) -> None:
    report = validate_workspace(tmp_path)
    assert not report.initialized
    assert not report.ok
    assert report.errors


def test_validate_initialized_and_updated_checklist(tmp_path: Path) -> None:
    init_workspace(tmp_path, ["claude"])
    report = validate_workspace(tmp_path)
    assert report.initialized
    assert report.ok
    assert report.total_items == len(CHECKS)
    assert report.total_done == 0
    assert any("memory/standards.md" in w for w in report.warnings)
    assert any("memory/architecture.md" in w for w in report.warnings)

    checklist_path = tmp_path / ".solidify" / "checklists" / "production-readiness.md"
    updated = checklist_path.read_text(encoding="utf-8").replace(
        "- [ ] **SEC-01**", "- [x] **SEC-01**"
    ).replace(
        "- [ ] **FAST-05**", "- [x] **FAST-05**"
    )
    checklist_path.write_text(updated, encoding="utf-8")

    report2 = validate_workspace(tmp_path)
    assert report2.total_done == 2
    assert report2.total_items == len(CHECKS)

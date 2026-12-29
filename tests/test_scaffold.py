"""Tests for Solidify workspace scaffolding."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from solidify_cli.scaffold import init_workspace


def test_init_workspace_creates_expected_structure(tmp_path: Path) -> None:
    res = init_workspace(tmp_path, ["claude", "copilot"], script_type="sh", include_polish=True)
    assert res.created_files
    assert not res.skipped_files

    assert (tmp_path / ".solidify" / "config.json").is_file()
    assert (tmp_path / ".solidify" / "memory" / "standards.md").is_file()
    assert (tmp_path / ".solidify" / "memory" / "architecture.md").is_file()
    assert (tmp_path / ".solidify" / "memory" / "decisions.md").is_file()
    assert (tmp_path / ".solidify" / "checklists" / "production-readiness.md").is_file()
    assert (tmp_path / ".solidify" / "workflows" / "full-production.yml").is_file()
    assert (tmp_path / ".solidify" / "scripts" / "check-prerequisites.sh").is_file()

    assert (tmp_path / ".claude" / "commands" / "solidify.audit.md").is_file()
    assert (tmp_path / ".claude" / "commands" / "solidify.polish.md").is_file()
    copilot_prompt = tmp_path / ".github" / "prompts" / "solidify.secure.prompt.md"
    assert copilot_prompt.is_file()
    assert "mode: agent" in copilot_prompt.read_text(encoding="utf-8")

    cfg = json.loads((tmp_path / ".solidify" / "config.json").read_text(encoding="utf-8"))
    assert cfg["agents"] == ["claude", "copilot"]
    assert cfg["script"] == "sh"
    assert "polish" in cfg["pillars"]


def test_init_workspace_no_polish_and_idempotency(tmp_path: Path) -> None:
    init_workspace(tmp_path, ["cursor"], include_polish=False, script_type="py")
    assert not (tmp_path / ".cursor" / "commands" / "solidify.polish.md").exists()
    assert (tmp_path / ".cursor" / "commands" / "solidify.fast.md").is_file()

    second = init_workspace(tmp_path, ["cursor"], include_polish=False, script_type="py")
    assert len(second.created_files) == 0
    assert len(second.skipped_files) > 0

    forced = init_workspace(tmp_path, ["cursor"], include_polish=False, script_type="py", force=True)
    assert len(forced.created_files) > 0
    assert len(forced.skipped_files) == 0


def test_init_workspace_dry_run_writes_nothing(tmp_path: Path) -> None:
    res = init_workspace(tmp_path, ["gemini"], dry_run=True)
    assert res.dry_run
    assert len(res.created_files) > 0
    assert not (tmp_path / ".solidify").exists()
    assert not (tmp_path / ".gemini").exists()


def test_init_workspace_supports_grok_and_cursor(tmp_path: Path) -> None:
    res = init_workspace(tmp_path, ["grok", "cursor"], script_type="py")
    assert (tmp_path / ".grok" / "commands" / "solidify.audit.md").is_file()
    assert (tmp_path / ".cursor" / "commands" / "solidify.audit.md").is_file()
    assert res.agent_keys == ["grok", "cursor"]


def test_init_workspace_rejects_unknown_agent(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="Unknown agent"):
        init_workspace(tmp_path, ["unknown-agent"])

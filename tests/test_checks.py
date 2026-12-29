"""Tests for Solidify's declarative pillar and check catalog."""

from __future__ import annotations

import re

from solidify_cli.checks import CHECKS, PILLARS, get_checks, get_pillar_counts
from solidify_cli.scaffold import get_assets_root


def test_pillar_and_check_counts() -> None:
    counts = get_pillar_counts()
    assert len(PILLARS) == 6
    assert counts == {
        "fast": 7,
        "ux": 6,
        "secure": 6,
        "scale": 6,
        "reliable": 7,
        "polish": 8,
    }
    assert len(CHECKS) == 40
    assert len(get_checks(include_polish=False)) == 32


def test_check_ids_are_unique_and_well_formed() -> None:
    ids = [c.id for c in CHECKS]
    assert len(ids) == len(set(ids))
    pillar_keys = {p.key for p in PILLARS}
    for check in CHECKS:
        assert check.pillar in pillar_keys
        assert re.fullmatch(r"[A-Z]+-\d{2}", check.id)
        assert check.prompt
        assert check.acceptance


def test_checklist_template_contains_all_checks() -> None:
    checklist = (get_assets_root() / "templates" / "checklist-template.md").read_text(
        encoding="utf-8"
    )
    for check in CHECKS:
        assert f"**{check.id}**" in checklist, f"Missing {check.id} in checklist-template.md"

"""End-to-end CLI tests for `solidify`."""

from __future__ import annotations

import json
from pathlib import Path

from typer.testing import CliRunner

from solidify_cli.checks import CHECKS
from solidify_cli.main import app

runner = CliRunner()


def test_cli_version_list_workflows() -> None:
    res = runner.invoke(app, ["version"])
    assert res.exit_code == 0
    assert "solidify-cli" in res.stdout

    res_list = runner.invoke(app, ["list", "--json"])
    assert res_list.exit_code == 0
    items = json.loads(res_list.stdout)
    assert len(items) == len(CHECKS)

    res_wf = runner.invoke(app, ["workflows"])
    assert res_wf.exit_code == 0
    assert "full-production" in res_wf.stdout
    assert "mvp-launch" in res_wf.stdout


def test_cli_init_audit_validate_flow(tmp_path: Path) -> None:
    proj = tmp_path / "demo"
    res_init = runner.invoke(app, ["init", str(proj), "--ai", "claude,antigravity"])
    assert res_init.exit_code == 0
    assert (proj / ".solidify" / "memory" / "standards.md").is_file()
    assert (proj / ".solidify" / "memory" / "architecture.md").is_file()
    assert (proj / ".solidify" / "memory" / "decisions.md").is_file()
    assert (proj / ".agents" / "workflows" / "solidify.audit.md").is_file()

    (proj / "server.py").write_text(
        'def q(c, x): return c.execute(f"SELECT * FROM t WHERE id={x}")\n',
        encoding="utf-8",
    )

    out_md = proj / ".solidify" / "audits" / "report.md"
    res_audit = runner.invoke(
        app,
        ["audit", str(proj), "--pillar", "secure", "--fail-on", "fail", "--output", str(out_md)],
    )
    assert res_audit.exit_code == 1
    assert out_md.is_file()

    res_audit_json = runner.invoke(app, ["audit", str(proj), "--json"])
    assert res_audit_json.exit_code == 0
    payload = json.loads(res_audit_json.stdout)
    assert payload["overall_score"] < 100

    res_val = runner.invoke(app, ["validate", str(proj)])
    assert res_val.exit_code == 0
    assert f"0/{len(CHECKS)}" in res_val.stdout

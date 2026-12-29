"""Tests for Solidify's heuristic static auditor."""

from __future__ import annotations

from pathlib import Path

from solidify_cli.auditor import audit_directory, render_markdown_report


def test_auditor_flags_security_and_ux_issues(tmp_path: Path) -> None:
    app_py = tmp_path / "app.py"
    app_py.write_text(
        "\n".join(
            [
                "import hashlib",
                'OPENAI_KEY = "' + "sk-" + "A1b2C3d4E5f6G7h8I9j0K1l2M3n4" + '"',
                "def get_user(cursor, user_id):",
                '    return cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")',
                "def hash_pw(pw):",
                "    return hashlib.md5(pw.encode()).hexdigest()",
                "def set_session(res, tok):",
                '    res.cookie("session", tok)',
            ]
        ),
        encoding="utf-8",
    )
    page_tsx = tmp_path / "Page.tsx"
    page_tsx.write_text(
        'export const Page = () => <img src="/gallery-item.png" />;\n',
        encoding="utf-8",
    )

    report = audit_directory(tmp_path)
    by_id = {f.check_id: f for f in report.findings}

    assert by_id["SEC-01"].status == "fail"
    assert by_id["SEC-02"].status == "fail"
    assert by_id["SEC-04"].status == "fail"
    assert by_id["SEC-06"].status == "fail"
    assert by_id["REL-05"].status == "fail"
    assert by_id["FAST-03"].status == "warn"
    assert by_id["UX-03"].status == "warn"

    md = render_markdown_report(report)
    assert "# Solidify Production Readiness Audit" in md
    assert "SEC-04" in md


def test_auditor_recognizes_hardened_patterns(tmp_path: Path) -> None:
    (tmp_path / ".gitignore").write_text(".env\n", encoding="utf-8")
    (tmp_path / "app.py").write_text(
        "\n".join(
            [
                "from argon2 import PasswordHasher",
                "import redis, structlog, opentelemetry",
                "from fastapi import FastAPI",
                "app = FastAPI()",
                '@app.get("/health")',
                "def health(limit: int = 20, role: str = 'viewer'):",
                "    return {'ok': True}",
            ]
        ),
        encoding="utf-8",
    )
    tests_dir = tmp_path / "tests"
    tests_dir.mkdir()
    (tests_dir / "test_app.py").write_text("def test_ok(): assert True\n", encoding="utf-8")

    report = audit_directory(tmp_path, pillar="secure")
    by_id = {f.check_id: f for f in report.findings}
    assert by_id["SEC-01"].status == "pass"
    assert by_id["SEC-02"].status == "pass"
    assert by_id["SEC-03"].status == "pass"
    assert by_id["SEC-04"].status == "pass"


def test_auditor_static_spa_and_logo_img_handling(tmp_path: Path) -> None:
    (tmp_path / "package.json").write_text(
        '{"name": "site", "dependencies": {"react": "^19.0.0"}, "devDependencies": {"vite": "^8.0.0"}}',
        encoding="utf-8",
    )
    (tmp_path / "App.tsx").write_text(
        'export const App = () => <img src={brandLogo} alt="Brand" className="brand-logo" />;\n',
        encoding="utf-8",
    )
    report = audit_directory(tmp_path)
    by_id = {f.check_id: f for f in report.findings}
    assert report.profile == "static-spa"
    assert by_id["FAST-03"].status == "pass"
    assert by_id["UX-03"].status == "warn"
    assert by_id["FAST-07"].status == "manual"
    assert by_id["SEC-05"].status == "manual"
    assert by_id["REL-01"].status == "manual"
    assert by_id["REL-03"].status == "manual"


def test_auditor_detects_abort_signal_timeout(tmp_path: Path) -> None:
    (tmp_path / "client.ts").write_text(
        "export async function post(url: string, controller: AbortController) {\n"
        "  return fetch(url, {\n"
        "    method: 'POST',\n"
        "    headers: { 'Content-Type': 'application/json' },\n"
        "    signal: controller.signal,\n"
        "  });\n"
        "}\n",
        encoding="utf-8",
    )
    report = audit_directory(tmp_path, pillar="reliable")
    by_id = {f.check_id: f for f in report.findings}
    assert by_id["REL-04"].status == "pass"

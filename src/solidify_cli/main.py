"""Solidify CLI — Spec Kit gets you building. Solidify gets you to production."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import typer
import yaml
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from solidify_cli import __version__
from solidify_cli.agents import AGENTS, detect_agents
from solidify_cli.auditor import audit_directory, render_markdown_report
from solidify_cli.checks import PILLAR_MAP, get_checks, get_pillar_counts
from solidify_cli.scaffold import get_assets_root, init_workspace
from solidify_cli.validator import validate_workspace

app = typer.Typer(
    name="solidify",
    help="Spec Kit gets you building. Solidify gets you to production.",
    no_args_is_help=True,
    add_completion=False,
)
console = Console()


def _parse_agents(raw: str) -> list[str]:
    keys = [k.strip().lower() for k in raw.split(",") if k.strip()]
    if not keys:
        raise typer.BadParameter("Provide at least one agent key.")
    if "all" in keys:
        return [k for k in AGENTS if k != "generic"]
    invalid = [k for k in keys if k not in AGENTS]
    if invalid:
        valid = ", ".join(sorted(AGENTS)) + ", all"
        raise typer.BadParameter(f"Unknown agent(s): {', '.join(invalid)}. Valid: {valid}")
    return keys


@app.command()
def version() -> None:
    """Show the installed Solidify CLI version."""
    console.print(f"[bold]solidify-cli[/bold] v{__version__}")


@app.command()
def check(
    path: Path = typer.Argument(Path("."), help="Project directory to inspect."),
) -> None:
    """Check Python environment, bundled assets, and detected AI coding agents."""
    table = Table(title="Solidify Environment Check", show_header=True, header_style="bold cyan")
    table.add_column("Component")
    table.add_column("Status")
    table.add_column("Details")

    table.add_row("Python", "[green]OK[/green]", sys.version.split()[0])
    table.add_row("Solidify", "[green]OK[/green]", f"v{__version__}")
    try:
        assets = get_assets_root()
        table.add_row("Assets", "[green]OK[/green]", str(assets))
    except FileNotFoundError as exc:
        table.add_row("Assets", "[red]MISSING[/red]", str(exc))

    for agent, found, reason in detect_agents(path.resolve()):
        status = "[green]DETECTED[/green]" if found else "[dim]not found[/dim]"
        table.add_row(f"Agent: {agent.name}", status, reason)

    console.print(table)


@app.command()
def init(
    project_name: str | None = typer.Argument(
        None, help="Directory name to create/initialize (omit when using --here)."
    ),
    here: bool = typer.Option(False, "--here", help="Initialize in the current directory."),
    ai: str = typer.Option(
        "claude",
        "--ai",
        help="Comma-separated agent key(s): claude, copilot, grok, cursor, gemini, codex, antigravity, generic, all.",
    ),
    script: str | None = typer.Option(
        None, "--script", help="Script flavor to copy: sh, ps, or py (defaults to OS)."
    ),
    no_polish: bool = typer.Option(
        False, "--no-polish", help="Exclude the optional Design Polish pillar command."
    ),
    force: bool = typer.Option(False, "--force", help="Overwrite existing Solidify files."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Preview files without writing."),
) -> None:
    """Bootstrap `.solidify/` and install `/solidify.*` commands for your AI agent."""
    if here and project_name:
        raise typer.BadParameter("Specify either PROJECT_NAME or --here, not both.")
    if not here and not project_name:
        raise typer.BadParameter("Provide PROJECT_NAME or pass --here.")

    if script is not None and script not in {"sh", "ps", "py"}:
        raise typer.BadParameter("--script must be one of: sh, ps, py.")

    target = Path.cwd() if here else Path.cwd() / (project_name or "")
    agent_keys = _parse_agents(ai)

    result = init_workspace(
        target,
        agent_keys,
        script_type=script,  # type: ignore[arg-type]
        include_polish=not no_polish,
        force=force,
        dry_run=dry_run,
    )

    mode = "[yellow]DRY RUN[/yellow] — " if result.dry_run else ""
    console.print(
        Panel.fit(
            f"{mode}Initialized Solidify in [bold]{result.target_dir}[/bold]\n"
            f"Agents: [cyan]{', '.join(result.agent_keys)}[/cyan] | "
            f"Scripts: [cyan]{result.script_type}[/cyan] | "
            f"Created: [green]{len(result.created_files)}[/green] | "
            f"Skipped: [yellow]{len(result.skipped_files)}[/yellow]",
            title="Solidify Ready",
            border_style="green",
        )
    )
    if not result.dry_run:
        console.print("\nNext steps inside your AI coding agent:")
        console.print("  1. [bold]/solidify.standards[/bold]  — Set your production SLOs & guardrails")
        console.print("  2. [bold]/solidify.audit[/bold]      — Audit the codebase across all pillars")
        console.print("  3. [bold]/solidify.plan[/bold]       — Prioritize fixes (P0 / P1 / P2)")
        console.print("  4. [bold]/solidify.tasks[/bold]      — Break fixes into ordered tasks")
        console.print("  5. [bold]/solidify.harden[/bold]     — Implement hardening changes")
        console.print("  6. [bold]/solidify.verify[/bold]     — Verify tests, metrics & gates")
        console.print("  7. [bold]/solidify.ship[/bold]       — Final release & rollback check")


@app.command("list")
def list_checks(
    pillar: str | None = typer.Option(
        None, "--pillar", "-p", help="Filter by pillar key: fast, ux, secure, scale, reliable, polish."
    ),
    json_out: bool = typer.Option(False, "--json", help="Output JSON."),
) -> None:
    """List all Solidify production-readiness pillars and checks."""
    if pillar and pillar not in PILLAR_MAP:
        raise typer.BadParameter(f"Unknown pillar `{pillar}`. Valid: {', '.join(PILLAR_MAP)}.")

    checks = get_checks(pillar=pillar)
    if json_out:
        payload = [
            {
                "id": c.id,
                "pillar": c.pillar,
                "title": c.title,
                "severity": c.severity,
                "prompt": c.prompt,
                "target": c.target,
            }
            for c in checks
        ]
        typer.echo(json.dumps(payload, indent=2))
        return

    counts = get_pillar_counts()
    table = Table(title="Solidify Checks Catalog", show_header=True, header_style="bold cyan")
    table.add_column("ID", style="bold")
    table.add_column("Pillar")
    table.add_column("Title")
    table.add_column("Severity")
    table.add_column("Target")
    for c in checks:
        sev_color = {
            "critical": "red",
            "high": "yellow",
            "medium": "blue",
            "low": "dim",
        }[c.severity]
        table.add_row(c.id, f"{c.pillar} ({counts[c.pillar]})", c.title, f"[{sev_color}]{c.severity}[/{sev_color}]", c.target)
    console.print(table)


@app.command()
def audit(
    path: Path = typer.Argument(Path("."), help="Target repository directory to audit."),
    pillar: str | None = typer.Option(
        None, "--pillar", "-p", help="Scope audit to one pillar: fast, ux, secure, scale, reliable, polish."
    ),
    no_polish: bool = typer.Option(False, "--no-polish", help="Exclude optional Design Polish checks."),
    output: Path | None = typer.Option(None, "--output", "-o", help="Write Markdown or JSON report to file."),
    json_out: bool = typer.Option(False, "--json", help="Emit JSON report to stdout."),
    fail_on: str | None = typer.Option(
        None, "--fail-on", help="Exit non-zero on findings with status: fail or warn."
    ),
) -> None:
    """Run a fast heuristic static audit across Solidify's production pillars."""
    if pillar and pillar not in PILLAR_MAP:
        raise typer.BadParameter(f"Unknown pillar `{pillar}`. Valid: {', '.join(PILLAR_MAP)}.")
    if fail_on and fail_on not in {"fail", "warn"}:
        raise typer.BadParameter("--fail-on must be either `fail` or `warn`.")

    report = audit_directory(path, pillar=pillar, include_polish=not no_polish)

    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        if output.suffix.lower() == ".json":
            output.write_text(json.dumps(report.to_dict(), indent=2) + "\n", encoding="utf-8")
        else:
            output.write_text(render_markdown_report(report), encoding="utf-8")

    if json_out:
        typer.echo(json.dumps(report.to_dict(), indent=2))
    else:
        score_color = "green" if report.overall_score >= 80 else ("yellow" if report.overall_score >= 60 else "red")
        console.print(
            Panel.fit(
                f"Target: [bold]{report.target}[/bold]\n"
                f"Profile: [cyan]{report.profile}[/cyan] | "
                f"Files scanned: {report.files_scanned} | "
                f"Score: [{score_color}]{report.overall_score}/100 (Grade {report.grade})[/{score_color}]",
                title="Solidify Audit",
                border_style=score_color,
            )
        )
        table = Table(show_header=True, header_style="bold cyan")
        table.add_column("Pillar")
        table.add_column("Score", justify="right")
        table.add_column("Pass", justify="right")
        table.add_column("Warn", justify="right")
        table.add_column("Fail", justify="right")
        table.add_column("Manual", justify="right")
        for ps in report.pillar_scores:
            table.add_row(
                ps.title,
                f"{ps.score}%",
                f"[green]{ps.passed}[/green]",
                f"[yellow]{ps.warned}[/yellow]",
                f"[red]{ps.failed}[/red]",
                f"[dim]{ps.manual}[/dim]",
            )
        console.print(table)

        actionable = [f for f in report.findings if f.status in {"fail", "warn"}]
        if actionable:
            console.print("\n[bold]Actionable Findings:[/bold]")
            for f in actionable:
                badge = "[red]FAIL[/red]" if f.status == "fail" else "[yellow]WARN[/yellow]"
                console.print(f"  {badge} [bold]{f.check_id}[/bold] {f.title}: {f.message}")
                for ev in f.evidence[:3]:
                    console.print(f"       [dim]- {ev}[/dim]")
        if output:
            console.print(f"\nReport written to [bold]{output}[/bold]")

    if fail_on == "fail" and any(f.status == "fail" for f in report.findings):
        raise typer.Exit(code=1)
    if fail_on == "warn" and any(f.status in {"fail", "warn"} for f in report.findings):
        raise typer.Exit(code=1)


@app.command()
def validate(
    path: Path = typer.Argument(Path("."), help="Project directory containing `.solidify/`."),
    strict: bool = typer.Option(False, "--strict", help="Exit non-zero on warnings too."),
) -> None:
    """Validate `.solidify/` workspace health and checklist completion."""
    report = validate_workspace(path)
    if not report.initialized:
        for err in report.errors:
            console.print(f"[red]ERROR:[/red] {err}")
        raise typer.Exit(code=1)

    table = Table(title="Solidify Checklist Progress", show_header=True, header_style="bold cyan")
    table.add_column("Pillar")
    table.add_column("Done", justify="right")
    table.add_column("Total", justify="right")
    table.add_column("Completion", justify="right")
    for p in report.progress:
        pct = round((p.done / p.total) * 100) if p.total else 0
        table.add_row(PILLAR_MAP[p.pillar].title, str(p.done), str(p.total), f"{pct}%")
    console.print(table)
    console.print(f"Overall: [bold]{report.total_done}/{report.total_items}[/bold] checks complete.")

    for err in report.errors:
        console.print(f"[red]ERROR:[/red] {err}")
    for warn in report.warnings:
        console.print(f"[yellow]WARN:[/yellow] {warn}")

    if report.errors or (strict and report.warnings):
        raise typer.Exit(code=1)


@app.command()
def workflows() -> None:
    """List bundled Spec-to-Production workflows."""
    assets = get_assets_root()
    wf_dir = assets / "workflows"
    table = Table(title="Solidify Workflows", show_header=True, header_style="bold cyan")
    table.add_column("ID", style="bold")
    table.add_column("Name")
    table.add_column("Steps", justify="right")
    table.add_column("Description")
    for wf_path in sorted(wf_dir.glob("*.yml")):
        data = yaml.safe_load(wf_path.read_text(encoding="utf-8")) or {}
        table.add_row(
            data.get("id", wf_path.stem),
            data.get("name", wf_path.stem),
            str(len(data.get("steps", []))),
            data.get("description", ""),
        )
    console.print(table)


@app.command()
def status(
    path: Path = typer.Argument(Path("."), help="Project directory containing `.solidify/`."),
) -> None:
    """Show quick status of Solidify workspace, checklist progress, and pillar summary."""
    validate(path=path, strict=False)


if __name__ == "__main__":
    app()

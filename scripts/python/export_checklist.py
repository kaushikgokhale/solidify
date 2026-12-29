"""Export Solidify's checklist progress as JSON for CI badges or dashboards."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from solidify_cli.validator import validate_workspace


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    report = validate_workspace(root)
    payload = {
        "ok": report.ok,
        "initialized": report.initialized,
        "done": report.total_done,
        "total": report.total_items,
        "percent": round((report.total_done / report.total_items) * 100) if report.total_items else 0,
        "pillars": [
            {"pillar": p.pillar, "done": p.done, "total": p.total}
            for p in report.progress
        ],
        "errors": report.errors,
        "warnings": report.warnings,
    }
    print(json.dumps(payload, indent=2))
    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

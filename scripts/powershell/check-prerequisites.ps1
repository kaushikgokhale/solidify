param(
    [string]$Root = "."
)

$ErrorActionPreference = "Stop"
$SolidifyDir = Join-Path $Root ".solidify"

if (-not (Test-Path $SolidifyDir -PathType Container)) {
    Write-Error "ERROR: $SolidifyDir not found. Run 'solidify init --here' first."
    exit 1
}

foreach ($rel in @("memory/standards.md", "config.json", "checklists/production-readiness.md")) {
    $full = Join-Path $SolidifyDir $rel
    if (-not (Test-Path $full -PathType Leaf)) {
        Write-Error "ERROR: Missing $full"
        exit 1
    }
}

Write-Host "OK: Solidify workspace verified at $SolidifyDir"

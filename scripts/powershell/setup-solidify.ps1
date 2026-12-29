param(
    [string]$Agent = "claude"
)

$ErrorActionPreference = "Stop"

if (Get-Command solidify -ErrorAction SilentlyContinue) {
    solidify init --here --ai $Agent
} elseif (Get-Command uvx -ErrorAction SilentlyContinue) {
    uvx --from git+https://github.com/kaushikgokhale/solidify.git solidify init --here --ai $Agent
} else {
    Write-Error "Install solidify-cli first (uv tool install or pip install)."
    exit 1
}

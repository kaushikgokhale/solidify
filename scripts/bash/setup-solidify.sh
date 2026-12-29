#!/usr/bin/env bash
set -euo pipefail

AGENT="${1:-claude}"
if command -v solidify >/dev/null 2>&1; then
  solidify init --here --ai "${AGENT}"
elif command -v uvx >/dev/null 2>&1; then
  uvx --from git+https://github.com/kaushikgokhale/solidify.git solidify init --here --ai "${AGENT}"
else
  echo "ERROR: Install solidify-cli first (pip install solidify-cli or uv tool install ...)." >&2
  exit 1
fi

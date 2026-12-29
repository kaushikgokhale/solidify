#!/usr/bin/env bash
set -euo pipefail

ROOT="${1:-.}"
SOLIDIFY_DIR="${ROOT}/.solidify"

if [ ! -d "${SOLIDIFY_DIR}" ]; then
  echo "ERROR: ${SOLIDIFY_DIR} not found. Run 'solidify init --here' first." >&2
  exit 1
fi

for req in "memory/standards.md" "config.json" "checklists/production-readiness.md"; do
  if [ ! -f "${SOLIDIFY_DIR}/${req}" ]; then
    echo "ERROR: Missing ${SOLIDIFY_DIR}/${req}" >&2
    exit 1
  fi
done

echo "OK: Solidify workspace verified at ${SOLIDIFY_DIR}"

#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
QUARTO_BIN="${QUARTO_BIN:-}"

if [[ -z "$QUARTO_BIN" ]]; then
  if command -v quarto >/dev/null 2>&1; then
    QUARTO_BIN="$(command -v quarto)"
  elif [[ -x "$PROJECT_DIR/.tools/quarto/bin/quarto" ]]; then
    QUARTO_BIN="$PROJECT_DIR/.tools/quarto/bin/quarto"
  else
    echo "Quarto blev ikke fundet. Se README.md." >&2
    exit 1
  fi
fi

cd "$PROJECT_DIR"
"$QUARTO_BIN" preview --to html


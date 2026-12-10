#!/usr/bin/env bash
# The monthly loans report:  bash scripts/run_report.sh 2026-10   (from any folder)
set -euo pipefail
cd "$(dirname "$0")/.."
uv run --with-requirements requirements.txt python -m loans.report --month "$1"

#!/usr/bin/env bash
# Lab 3.1, tests for the rates.
source "$(dirname "$0")/common.sh"
lab start 3.1 --discard
cd "$WS/3.1/loans-report"
ident
uv run -q pytest -q || echo "pytest exit code $? (5 means no tests were collected)"
cp "$KIT/files/test_metrics.py" tests/test_metrics.py
(uv run -q pytest -q | tail -n 3) || true
reference "lab/3.2~1:loans/metrics.py" > loans/metrics.py
uv run -q pytest -q | tail -n 1
git add tests loans
git commit -q -m "Test the rate functions and give no rate for an empty month"
lab check 3.1

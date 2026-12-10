#!/usr/bin/env bash
# Lab 3.3, results with their command.
source "$(dirname "$0")/common.sh"
lab start 3.3 --discard
cd "$WS/3.3/loans-report"
ident
uv run -q python -m loans.report --month 2026-10 --format markdown
cp "$KIT/files/README_v1.md" README.md
cp "$KIT/files/CHANGELOG.md" CHANGELOG.md
uv run -q tools/check_readme.py
git add README.md CHANGELOG.md
git commit -q -m "Write the rebuild steps, the October results and the change log"
git tag -a v1.0.0 -m "Loans report 1.0.0"
git log --oneline --decorate -n 2
lab check 3.3

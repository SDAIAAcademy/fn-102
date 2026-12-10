#!/usr/bin/env bash
# Lab 3.2, a pipeline on every push.
source "$(dirname "$0")/common.sh"
lab start 3.2 --discard
cd "$WS/3.2/loans-report"
ident
mkdir -p .github/workflows
cp "$KIT/files/tests.yml" .github/workflows/tests.yml
git add .github
git commit -q -m "Run the tests on every push"
uv run -q tools/ci_local.py | tail -n 2
git switch -q seeded/overdue-boundary
git merge -q --no-edit main
(uv run -q tools/ci_local.py | tail -n 4) || echo "the seeded defect fails, as it should"
git switch -q main
git push -q origin main
lab check 3.2

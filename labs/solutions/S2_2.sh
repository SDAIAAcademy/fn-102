#!/usr/bin/env bash
# Lab 2.2, both changes survive (one person playing all three roles).
source "$(dirname "$0")/common.sh"
lab start 2.2 --discard
cd "$WS/2.2/loans-report"
ident
git fetch -q origin
git merge --no-ff -q -m "Merge pull request 2: the members column" origin/feature/members-column
if git merge --no-ff -m "Merge pull request 3: the returns column" origin/feature/returns-column; then
  echo "expected a conflict"
  exit 1
fi
git diff --name-only --diff-filter=U
grep -n -A4 '<<<<<<<' loans/report.py | head -n 12
reference "lab/2.3~1:loans/metrics.py" > loans/metrics.py
reference "lab/2.3~1:loans/report.py" > loans/report.py
uv run -q --no-project --with-requirements requirements.txt python -m loans.report --month 2026-10 | head -n 3
git add loans
git commit -q --no-edit
git push -q origin main
git log --oneline --graph | head -n 8
lab check 2.2

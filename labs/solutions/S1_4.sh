#!/usr/bin/env bash
# Lab 1.4, recover and revert.
source "$(dirname "$0")/common.sh"
lab start 1.4 --discard
cd "$WS/1.4/loans-report"
ident
git log --oneline --graph | head -n 12
gone=$(git log --format=%h -S'def loans_per_member' -- loans/metrics.py | head -n 1)
echo "== the function disappeared in: $(git log -1 --format='%h %s' "$gone")"
git show "$gone^:loans/metrics.py" > ../metrics_before.py
uv run -q --no-project python "$SOL/files/restore_function.py" ../metrics_before.py loans/metrics.py
git diff "$gone^" "$gone" -- loans/report.py | git apply -R
git add loans
git commit -q -m "Restore loans_per_member and its report column"
bad=$(git log --format=%h --fixed-strings --grep='Simplify the renewal rate' -n 1)
git revert --no-edit "$bad"
git log --oneline | head -n 3
lab check 1.4

#!/usr/bin/env bash
# Lab 2.1, a pull request for the overdue rate. The reference commits are on ref/2.1 of the checkpoints.
source "$(dirname "$0")/common.sh"
lab start 2.1 --discard
cd "$WS/2.1/loans-report"
ident
git switch -c feature/overdue-rate
for n in 2 1 0; do
  reference "ref/2.1~$n:loans/metrics.py" > loans/metrics.py
  reference "ref/2.1~$n:loans/report.py" > loans/report.py
  git commit -q -am "$(git -C "$WS/checkpoints" log -1 --format=%s "ref/2.1~$n")"
done
uv run -q --no-project --with-requirements requirements.txt python -m loans.report --month 2026-10 | head -n 3
git push -q -u origin feature/overdue-rate
cp "$SOL/files/pull-request.md" ../pull-request.md
git log --oneline main..feature/overdue-rate
lab check 2.1

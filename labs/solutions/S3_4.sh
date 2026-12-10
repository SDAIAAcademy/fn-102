#!/usr/bin/env bash
# Lab 3.4, rebuild from the README alone. Follows each step literally and logs what happens.
source "$(dirname "$0")/common.sh"
lab start 3.4 --discard
cd "$WS/3.4/workspace"
git clone -q ../hub/visits-report.git visits-report
cd visits-report
step() {
  echo "== step $1: $2"
  shift 2
  if "$@" > ../step.log 2>&1; then echo "ok"; else echo "FAILED"; tail -n 2 ../step.log; fi
}
step 2 "install from the lock" uv sync --locked
step 3 "tests" uv run --frozen pytest -q
step 4 "run" uv run --frozen python visits/report.py --month 2026-10
uv run -q --frozen python -m visits.report --month 2026-10 > ../printed.md
sed -n '/^| Branch/,$p' README.md > ../published.md
step 5 "compare" diff --strip-trailing-cr ../printed.md ../published.md
mkdir -p ../../issues
cp "$SOL/files/issue-1.md" "$SOL/files/issue-2.md" "$SOL/files/issue-3.md" ../../issues/
lab check 3.4

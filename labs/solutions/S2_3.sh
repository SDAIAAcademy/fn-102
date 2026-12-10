#!/usr/bin/env bash
# Lab 2.3, lock and rebuild.
source "$(dirname "$0")/common.sh"
lab start 2.3 --discard
cd "$WS/2.3/loans-report"
ident
cat requirements.txt
uv init -q --bare --name loans-report --python 3.12
uv python pin 3.12
uv add -q -r requirements.txt
uv add -q --dev pytest
git rm -q requirements.txt
cp "$KIT/files/run_report_locked.sh" scripts/run_report.sh
grep -A3 '^dependencies' pyproject.toml
git add pyproject.toml uv.lock .python-version scripts
git commit -q -m "Declare the dependencies and lock them with uv"
bash scripts/run_report.sh 2026-10 | tail -n 1
git clone -q . ../fresh
cd ../fresh
uv sync --locked > ../install.log 2>&1
uv run --locked python -m loans.report --month 2026-10 | tail -n 1
tail -n 3 ../install.log
lab check 2.3

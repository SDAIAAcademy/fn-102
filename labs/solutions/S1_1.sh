#!/usr/bin/env bash
# Lab 1.1, three faults in the project tree. Ends with PASS when the lab's check passes.
source "$(dirname "$0")/common.sh"
lab start 1.1 --discard
cd "$WS/1.1/loans-report"
pwd
ls

echo "== run it as the README says, from the scripts folder"
(cd scripts && bash run_report.sh 2026-10 2>&1 | tail -n 1) || true

echo "== fault 1: the data folder is a drive of one computer"
grep data_dir config/settings.ini
(LOANS_DATA_DIR=data/raw uv run -q --no-project --with-requirements requirements.txt python -m loans.report --month 2026-10 2>&1 | tail -n 1) || true
sed -i 's|^data_dir = .*|data_dir = data/raw|' config/settings.ini

echo "== fault 2: the old output is read-only"
ls -l output/report-2026-10.csv
chmod u+w output/report-2026-10.csv

echo "== fault 3: the script only works from the scripts folder"
(bash scripts/run_report.sh 2026-10 2>&1 | tail -n 1) || true
sed -i 's|^cd \.\.$|cd "$(dirname "$0")/.."|' scripts/run_report.sh

here="$PWD"
(cd .. && bash "$here/scripts/run_report.sh" 2026-10 | tail -n 2)
lab check 1.1

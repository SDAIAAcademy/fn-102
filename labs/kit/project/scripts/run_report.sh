#!/usr/bin/env bash
# The monthly loans report. Run it from the scripts folder:  bash run_report.sh 2026-10
cd ..
uv run --with-requirements requirements.txt python -m loans.report --month "$1"

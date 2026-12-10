#!/usr/bin/env bash
# The monthly loans report:  bash run_report.sh 2026-10
cd D:/LibraryShare/loans-report
uv run --with-requirements requirements.txt python -m loans.report --month "$1"

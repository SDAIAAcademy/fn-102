#!/usr/bin/env bash
# Lab 1.2, one pipeline per question.
source "$(dirname "$0")/common.sh"
lab start 1.2 --discard
cd "$WS/1.2/loan-logs"
head -n 3 data/raw/loans-2026-08.log
wc -l data/raw/*.log
echo "== the trap: uniq without sort counts runs, not totals (rows printed):"
grep '|LOAN|' data/raw/loans-2026-10.log | cut -d'|' -f2 | uniq -c | wc -l
cp "$SOL/files/counts.sh" counts.sh
bash counts.sh
echo "exit code: $?"
lab check 1.2

#!/usr/bin/env bash
# Five questions over the branch loan logs, one pipeline each. Run it from loan-logs: bash counts.sh
set -uo pipefail
logs=data/raw

echo "1. Loans in October"
grep -c '|LOAN|' "$logs/loans-2026-10.log"

echo "2. Loans per month"
grep -h '|LOAN|' "$logs"/*.log | cut -c1-7 | sort | uniq -c

echo "3. Loans per branch and month"
grep -h '|LOAN|' "$logs"/*.log | cut -d'|' -f1,2 | cut -c1-7,11- | tr 'a-z' 'A-Z' | sort | uniq -c

echo "4. The busiest branch-month"
grep -h '|LOAN|' "$logs"/*.log | cut -d'|' -f1,2 | cut -c1-7,11- | tr 'a-z' 'A-Z' | sort | uniq -c | sort -rn | head -n 1

echo "5. Malformed lines (not a header, not a comment, not six fields)"
grep -h -v -E '^(#|date[|])' "$logs"/*.log | awk -F'|' 'NF != 6' | wc -l

#!/usr/bin/env bash
# Lab 2.4, leaks out of history: audit, rotate, clean, verify, block.
source "$(dirname "$0")/common.sh"
lab start 2.4 --discard
cd "$WS/2.4/loans-report"
ident
echo "== audit"
git log --oneline --stat | head -n 40
(uv run -q tools/scan_secrets.py --history | tail -n 6) || true
git rev-list --objects --all | git cat-file --batch-check='%(objectsize) %(rest)' | sort -rn | head -n 3
cp "$SOL/files/findings.md" ../findings.md
echo "== rotate first"
uv run -q ../keyservice.py rotate
echo "== then clean every commit"
uvx -q --from git-filter-repo git-filter-repo --invert-paths --path config/settings.ini --path exports/borrowers_2026-10.csv --force
echo "== verify"
test -z "$(git rev-list --all -- config/settings.ini exports/borrowers_2026-10.csv)"
if git log --all -p | grep -q 'SNBL-7Hq2'; then echo "the key is still in history"; exit 1; fi
echo "== block a repeat"
mkdir -p .githooks
cp "$SOL/files/pre-commit" .githooks/pre-commit
chmod +x .githooks/pre-commit
git config core.hooksPath .githooks
git add .githooks
git commit -q -m "Block keys and borrower records before they are committed"
git remote add origin ../hub/loans-report.git
git push -q --force origin main
lab check 2.4

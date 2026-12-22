---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.7.1"
lab: "2.4"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D2_4_leaks_history.html"
---

# Lab 2.4 · Leaks out of history

Find a seeded key and a data dump in history, rotate the key and remove both from every commit, after listing all six seeded problems with a fix for each.

Day 2 · Session 4: Secrets and large files

### Goal

Before the course, the analyst had put the report in Git on the shared server. The data protection officer asks what leaked. Find all six seeded problems, then do what the order demands for the two worst: rotate the key, remove the key file and the borrower export from every commit, and add a hook that blocks a repeat.

## What you need

- The workspace; this lab starts from the saved state `start/2.4`: eight commits with seeded leaks
- `2.4/findings.md` (the table to fill), `2.4/keyservice.py` (a stand-in for the catalogue's key console)
- git-filter-repo, run through uv: `uvx --from git-filter-repo git-filter-repo`
- AI policy: tutor

### Audit the repository for six problems 7 min

```bash
# file: terminal
uv run lab.py start 2.4
cd 2.4/loans-report
git log --oneline --stat
uv run tools/scan_secrets.py --history
git rev-list --objects --all | git cat-file --batch-check='%(objectsize) %(rest)' | sort -rn | head -n 3
grep -rn 'D:/' scripts config
```

The scanner finds some; reading finds the rest. Fill one row of `../findings.md` per problem: where (file, and commit if it is only in history), what, and the fix.

### Rotate the key 3 min

```bash
# file: terminal
uv run ../keyservice.py status
uv run ../keyservice.py rotate
uv run ../keyservice.py try CTLG-7Hq2Vx9Lm4Rt8Wc3Nb6Kp1Zd
```

Rotate first: the key has been readable by everyone with a clone since the first commit. Cleaning history does not reach their copies; revoking it does.

### Remove the key file and the dump from every commit 7 min

```bash
# file: terminal
uvx --from git-filter-repo git-filter-repo --invert-paths \
  --path config/settings.ini --path exports/borrowers_2026-10.csv --force
git log --oneline
```

Every commit id from the first one on changes. git-filter-repo also removes the `origin` remote on purpose, so that you do not push by accident.

### Verify that nothing is left 3 min

```bash
# file: terminal
git rev-list --all -- config/settings.ini exports/borrowers_2026-10.csv   # prints nothing
git log --all -p | grep -c CTLG-7Hq2                                       # 0
uv run tools/scan_secrets.py --history
```

What does the scanner still report, and which row of your findings is it?

### Add a hook that blocks a repeat 5 min

```bash
# file: .githooks/pre-commit
#!/bin/sh
# Block a commit that adds a key, a password or borrower records.
exec uv run --quiet tools/scan_secrets.py --staged
```

```bash
# file: terminal
chmod +x .githooks/pre-commit
git config core.hooksPath .githooks
git add .githooks && git commit -m "Block keys and borrower records before they are committed"
git remote add origin ../hub/loans-report.git
git push --force origin main
uv run ../../lab.py check 2.4
```

### ✱ Stretch

Do the same with the tools teams use: a `.pre-commit-config.yaml` with the `gitleaks` hook of the gitleaks repository, installed with `uvx pre-commit install`. Compare what gitleaks finds with the course scanner.

## Check yourself

1. Why rotate before rewriting history, not after?
2. After your force-push, which copies of the old history still exist, and what must happen to each?
3. Which two of the six problems does no scanner find, and how did you find them?

---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.7.2"
lab: "1.3"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D1_3_first_commits.html"
---

# Lab 1.3 · Five small commits

Put the library project under version control with an ignore file and five small commits, moving the access key into an ignored file before the first commit.

Day 1 · Session 3: First commits

### Goal

Put the loans report under version control so that its history starts clean: an ignore file first, the access key out of the settings before anything is committed, then five small commits that each say why.

## What you need

- The workspace; this lab starts from the saved state `start/1.3`: the report after lab 1.1, still with its outputs, the borrower export and the key
- Your Git identity set (`git config user.name` prints your name)
- AI policy: tutor

### git init, and a first look with git status 3 min

```bash
# file: terminal
uv run lab.py start 1.3
cd 1.3/loans-report
git init -b main
git status
```

Everything is "untracked". Before you add anything, list what must never be committed.

### Write .gitignore for outputs, exports, caches and .env 6 min

```bash
# file: .gitignore
# outputs: rebuilt by the report
output/
# borrower records: personal data
exports/
# secrets
.env
# Python caches and environments
__pycache__/
.venv/
```

```bash
# file: terminal
git status --short
git status --ignored --short
```

### Move the key from settings.ini into .env 4 min

`config/settings.ini` holds `api_key = CTLG-...`. Move the line's value into `.env` as `CATALOGUE_API_KEY=...`, delete the line from the settings, and write a `.env.example` that names the variable with no value.

```bash
# file: terminal
grep -n api_key config/settings.ini
git check-ignore -v .env      # proves .env is ignored, and by which line
```

### Five small commits with clear messages 9 min

One idea per commit, a subject in the imperative that says what and why. For example:

```bash
# file: terminal
git add loans scripts requirements.txt .gitattributes
git commit -m "Add the loans report code"
git add .gitignore
git commit -m "Ignore outputs, exports, caches and the .env file"
git add config .env.example
git commit -m "Keep the catalogue key in .env, not in settings.ini"
git add data
git commit -m "Add the synthetic loan logs and the branch list"
git add README.md
git commit -m "Say how to run the report"
git log --oneline
```

### Check that nothing ignored is tracked 3 min

```bash
# file: terminal
git ls-files | grep -E 'output/|exports/|\.env$'    # prints nothing
git log --all -p | grep -c CTLG-                    # 0
uv run ../../lab.py check 1.3
```

### ✱ Stretch

Change two unrelated lines of `README.md`, then use `git add -p` to put them into two separate commits.

## Check yourself

1. What is in the staging area right after `git add .gitignore`, and what is in the last commit?
2. You add `output/` to `.gitignore` after committing a file in it. Is the file still tracked?
3. Why commit the ignore file before the code, not after?

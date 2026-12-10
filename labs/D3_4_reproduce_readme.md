---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.1.0"
lab: "3.4"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D3_4_reproduce_readme.html"
---

# Lab 3.4 · Rebuild from the README alone

Rebuild a supplied project from its README alone on a clean workspace and file an issue for each failed step.

Day 3 · Session 4: Reproduction from a README

### Goal

The systems administrator's visits report says it can be rebuilt from its README. Prove or disprove it: follow the README literally in an empty workspace, and file one issue for each step that fails, written so that the systems administrator can reproduce and fix it without asking you anything.

## What you need

- The workspace; this lab starts from the tag `start/3.4`: a hub with the visits report, and an empty `3.4/workspace`
- `3.4/issue-template.md`; on the class host, its issue tracker
- AI policy: tutor. Follow the README, not an assistant's idea of what it meant

### Clone into a clean workspace 3 min

```bash
# file: terminal
uv run lab.py start 3.4
cd 3.4/workspace
git clone ../hub/visits-report.git visits-report
cd visits-report
cat README.md
```

### Follow each step literally and log what happens 10 min

Type each command exactly as written. After each one write down: the step, the command, the last lines of the output, and whether it did what the README says. When a step fails, try the obvious workaround so you can go on, and note it.

```bash
# file: terminal
uv sync --locked
uv run pytest
uv run python visits/report.py --month 2026-10
```

Step 5 compares with the published table: put the command's output and the README's table side by side (`diff --strip-trailing-cr` helps on Windows).

### File one issue per failed step 8 min

Copy `../../issue-template.md` once per failure into `3.4/issues/` (or open an issue on the class host). One problem per issue: the step, the exact command, what happened, what the README promised, the workaround if any, and your machine.

```bash
# file: terminal
mkdir -p ../../issues
cp ../../issue-template.md ../../issues/01-install.md
```

### Swap issues with a neighbour and confirm one 4 min

Read a neighbour's issues. Pick one and reproduce it from their text alone. Could you? If not, what was missing?

```bash
# file: terminal
uv run ../../../lab.py check 3.4
```

### ✱ Stretch

Propose the fix for one issue: a branch with the change, and a pull request description that links the issue and says how to check the fix.

## Check yourself

1. Which failure would a person who "just knows" uv have fixed without noticing, and why is that a problem?
2. Did running a later step change any file of the repository? Which one, and is that another issue?
3. What will your peer reproduction on the capstone day check in your own README?

---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.7.1"
lab: "2.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D2_1_pull_request.html"
---

# Lab 2.1 · A pull request for the overdue rate

Open a pull request that adds an overdue-rate metric to the report and answer two review comments with commits on the same branch.

Day 2 · Session 1: Branches and pull requests

### Goal

The head of branch services wants to know whether reminder letters work. Add an overdue rate to the report on a branch of its own, open a pull request, and answer the two review comments with commits on the same branch.

## What you need

- The workspace; this lab starts from the saved state `start/2.1`, cloned from a hub (`2.1/hub/loans-report.git`) that stands for the class Git host
- `2.1/review-comments.md` (the two comments) and `2.1/pull-request.md` (the description to fill in)
- On a real host: your account and SSH key from Day 1 (optional; the hub works offline)
- AI policy: tutor

### Branch from main and add overdue_rate 7 min

```bash
# file: terminal
uv run lab.py start 2.1
cd 2.1/loans-report
git switch -c feature/overdue-rate
```

In `loans/metrics.py` add a function `overdue_rate(events, branch)`: of the branch's RETURN events, the share whose return day is after the due date. A RETURN line carries its due date in the last field.

### Add the column to the report and run it 4 min

Add `"Overdue"` to `HEADER` in `loans/report.py` and the matching cell to the row, then:

```bash
# file: terminal
uv run --with-requirements requirements.txt python -m loans.report --month 2026-10
git commit -am "Add the overdue rate to the report"
```

BR01 should show 19.5%.

### Push the branch and write the pull request description 5 min

```bash
# file: terminal
git push -u origin feature/overdue-rate
```

On the class host, open a pull request from `feature/overdue-rate` into `main`. Offline, fill in `../pull-request.md`: what changes, why, how a reviewer checks it (the command and the number to expect).

### Answer the two review comments with commits 7 min

```bash
# file: terminal
cat ../review-comments.md
```

One commit per comment, on the same branch, each with a message that says what it answers. Then push again: the pull request updates by itself. Reply under each comment with the commit id.

```bash
# file: terminal
git commit -am "Show n/a when a branch had no returns"
git commit -am "Name the column Overdue rate and say what counts as overdue"
git push
```

The September report still stops with an error after this step: `renewal_rate` divides by zero for BR05 too. You fix that in Lab 3.1.

### Check the branch on the hub 2 min

```bash
# file: terminal
git log --oneline main..feature/overdue-rate
uv run ../../lab.py check 2.1
```

### ✱ Stretch

Create an SSH key (`ssh-keygen -t ed25519`), add the public half to your account on the class host, set the remote to its SSH address with `git remote set-url` and push over SSH.

## Check yourself

1. Why answer a review comment with a new commit rather than a new branch?
2. What does a reviewer need from your description to check the change in two minutes?
3. What exactly is the pull request: a Git object, or something the host keeps?

---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.7.1"
lab: "2.2"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D2_2_merge_conflict.html"
---

# Lab 2.2 · Both changes survive

In teams of three, resolve a seeded conflict between two colleagues' pull requests so that both new report columns survive. AI off for the first attempt.

Day 2 · Session 2: Merge conflicts

### Goal

The membership officer added a "Members" column and the circulation officer a "Returns" column, each in a pull request, each in the same lines. Merge both into `main` so that both columns survive, with a history that shows what happened.

## What you need

- The workspace; this lab starts from the saved state `start/2.2`, with a hub that holds `main`, `feature/members-column` and `feature/returns-column`
- A team of three, each on their own laptop with their own copy of the lab, or one person playing all three roles
- AI policy: **off** for the first attempt. The conflict is the skill the defence asks for

### Take roles and read both branches 4 min

Integrator merges, Reviewer reads the result, Tester runs the report. Swap roles if you redo the lab.

```bash
# file: terminal
uv run lab.py start 2.2
cd 2.2/loans-report
git fetch origin
git log --oneline --graph --all | head -n 12
git diff main origin/feature/members-column
git diff main origin/feature/returns-column
```

### Merge the members branch 3 min

```bash
# file: terminal
git merge --no-ff origin/feature/members-column -m "Merge pull request 2: the members column"
```

No conflict: nothing changed on `main` since the members branch was created.

### Merge the returns branch and read the conflict 5 min

```bash
# file: terminal
git merge --no-ff origin/feature/returns-column
git status
git diff
```

Between `<<<<<<<` and `=======` is `main` as it is now (with the members change); between `=======` and `>>>>>>>` is the returns branch. Neither side is wrong.

### Resolve so both columns stay, and run the report 8 min

In `loans/report.py` write one `HEADER` with both new columns and one row with both cells, in the same order. In `loans/metrics.py` keep both new functions. Remove every marker line.

```bash
# file: terminal
grep -n '<<<<<<<\|>>>>>>>' loans/*.py      # prints nothing when you are done
uv run --with-requirements requirements.txt python -m loans.report --month 2026-10
```

The Tester checks BR01: Members 79, Returns 159.

### Review, commit and push the merge 5 min

```bash
# file: terminal
git diff --staged          # the Reviewer reads this
git add loans
git commit                 # keeps the merge message; add a line on how you resolved it
git push origin main
git log --oneline --graph | head -n 8
uv run ../../lab.py check 2.2
```

### ✱ Stretch

In a copy of the repository, integrate the returns branch with `git rebase` instead of a merge, then compare the two graphs. Which history tells a reviewer more, and why is rebasing a branch others already pulled a bad idea?

## Check yourself

1. Why did the first merge go through and the second one conflict?
2. What would `git checkout --theirs loans/report.py` have done to the members column?
3. What does the merge commit have that a normal commit does not?

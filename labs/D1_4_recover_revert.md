---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.7.1"
lab: "1.4"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D1_4_recover_revert.html"
---

# Lab 1.4 · Recover and revert

Recover a deleted function and revert a bad commit on a supplied repository, keeping every existing commit. AI off for the first attempt.

Day 1 · Session 4: Reading and undoing history

### Goal

The head of branch services says two things are wrong with the October report: the "Loans per member" column has vanished, and the renewal rates look too low. Find the two commits responsible in a repository the team already shares, and undo each without losing any commit.

## What you need

- The workspace; this lab starts from the saved state `start/1.4` (commit `4f2ed48`): ten commits by the analyst, the systems administrator and the membership officer
- AI policy: **off** for the first attempt. Use `git help <command>`; ask the trainer after ten minutes

### Read the graph with git log --oneline --graph 4 min

```bash
# file: terminal
uv run lab.py start 1.4
cd 1.4/loans-report
git log --oneline --graph
git log --stat -n 3
```

Which commits touched `loans/metrics.py`? `git log --oneline -- loans/metrics.py` answers it.

### Find the commit that deleted loans_per_member 5 min

```bash
# file: terminal
git log --oneline -S'def loans_per_member' -- loans/metrics.py
git show 9cf934f
```

`-S` finds the commits that added or removed the text. The newest one is the deletion. Read the whole commit: what else did it change that you want to keep?

### Restore the function from the commit before it 6 min

```bash
# file: terminal
git show 9cf934f^:loans/metrics.py | less     # the file just before the deletion
```

Copy `loans_per_member` back into `loans/metrics.py` (give it a docstring like its neighbours) and put the column back in `loans/report.py`: the commit's diff shows the two lines. Run the report, then commit.

```bash
# file: terminal
uv run --with-requirements requirements.txt python -m loans.report --month 2026-10
git commit -am "Restore loans_per_member and its report column"
```

### Find the renewal-rate commit and revert it 6 min

```bash
# file: terminal
git log --oneline --grep='renewal'
git show ce47da9
git revert ce47da9
```

The renewal rate now divides by every event, not by loans. `git revert` adds a new commit that undoes it; the bad commit stays in the history, where everyone can see what happened.

### Check: the report is right and no commit was lost 4 min

```bash
# file: terminal
git log --oneline --graph | head -n 4
git merge-base --is-ancestor start/1.4 HEAD && echo "every old commit is still here"
uv run ../../lab.py check 1.4
```

BR01's renewal rate should read 21.2%.

### ✱ Stretch

Write one line for the head of branch services on why `git reset --hard 9cf934f^` would have been wrong here once others have pulled the commits, even though it "fixes" both problems at once.

## Check yourself

1. Why not `git revert 9cf934f` for the deleted function?
2. What does `9cf934f^` mean?
3. After your revert, how many commits does the history have, and which one would a newcomer read to learn what happened?
4. On paper, without a terminal: annotate the graph of `labs/practice/history_graph.md` with the commit and the command for each of its three mistakes.

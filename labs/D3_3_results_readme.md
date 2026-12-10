---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.1.0"
lab: "3.3"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D3_3_results_readme.html"
---

# Lab 3.3 · Results with their command

Write the rebuild steps and a results table produced by one command, check the README against that command, and tag the first release.

Day 3 · Session 3: A README that reports results

### Goal

Rewrite the README so that a stranger can rebuild the report from a clean clone and gets the same October numbers, shown in a table produced by one command that is written next to it. Then record the release in a change log and a tag.

## What you need

- The workspace; this lab starts from the tag `start/3.3`: tests, a pipeline and `tools/check_readme.py`
- AI policy: tutor. An assistant may suggest wording; every command in the README is one you ran

### Write the rebuild steps from a clean clone 6 min

```bash
# file: terminal
uv run lab.py start 3.3
cd 3.3/loans-report
```

Start the README's "Rebuild it" section from nothing: what to install, then every command, in order, with what each prints. Try each one as you write it.

```bash
# file: README.md
git clone <the repository's address> loans-report
cd loans-report
uv sync --locked
uv run pytest
uv run python -m loans.report --month 2026-10 --format markdown
```

### Produce the results table with one command 5 min

```bash
# file: terminal
uv run python -m loans.report --month 2026-10 --format markdown
```

Copy nothing by hand into a table: the command's output is the table.

### Put the table and its command in the README 5 min

Under a heading "Results: October 2026", write the marker line, then paste the output right below it, then one sentence on what each rate means.

```markdown
<!-- file: README.md -->
<!-- results: uv run python -m loans.report --month 2026-10 --format markdown -->
| Branch   | Loans   | Renewal rate   | ...
```

### Check the README against the command 4 min

```bash
# file: terminal
uv run tools/check_readme.py
```

It runs the command named in the marker and compares, line by line. Change one number in the README and run it again to see a stale table caught.

### A change log entry and the tag v1.0.0 5 min

Create `CHANGELOG.md` with a section `## [1.0.0]` and the headings Added, Fixed, Removed: what a reader of the report needs to know changed.

```bash
# file: terminal
git add README.md CHANGELOG.md
git commit -m "Write the rebuild steps, the October results and the change log"
git tag -a v1.0.0 -m "Loans report 1.0.0"
git push origin main --tags
uv run ../../lab.py check 3.3
```

### ✱ Stretch

Write under the table the commit id the numbers came from (`git rev-parse --short HEAD` before you commit the README), and say in one line why that id can never be the README's own commit.

## Check yourself

1. Which step of your README would fail first on a laptop with no Python at all?
2. How will the next person who changes the report notice that the README's table is stale?
3. What does the tag give the head of branch services that a commit id does not?

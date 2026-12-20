---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.5.0"
lab: "3.2"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D3_2_ci_pipeline.html"
---

# Lab 3.2 · A pipeline on every push

Add a pipeline that installs from the lock file and runs the tests on every push, run it on main and on a seeded defect, and read both results.

Day 3 · Session 2: Continuous integration

### Goal

Add a pipeline that installs exactly what the lock file says and runs the tests on every push. Show it green on `main` and red on the membership officer's branch, which carries a seeded defect.

## What you need

- The workspace; this lab starts from the saved state `start/3.2`: the tested project, `tools/ci_local.py`, and the branch `seeded/overdue-boundary` on the hub
- On the class host: a runner for Forgejo Actions, GitLab CI or GitHub Actions (optional; `ci_local.py` runs the same steps here)
- AI policy: tutor

### Read a workflow file 4 min

A workflow names its trigger (`on`), the machine (`runs-on`) and the steps. A `uses` step runs a published action; a `run` step runs shell commands.

```bash
# file: terminal
uv run lab.py start 3.2
cd 3.2/loans-report
sed -n '1,40p' tools/ci_local.py
```

### Write tests.yml: checkout, uv, sync from the lock, pytest 7 min

```yaml
# file: .github/workflows/tests.yml
name: tests
on:
  push:
  pull_request:
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v10
      - name: Install exactly what the lock file says
        run: uv sync --locked
      - name: Run the tests
        run: uv run pytest
```

Forgejo reads `.forgejo/workflows`, and this folder when that one is missing. A Forgejo runner may need `runs-on: docker`; ask the trainer for the cohort's label.

```bash
# file: terminal
git add .github && git commit -m "Run the tests on every push"
```

### Run it with the local runner 4 min

```bash
# file: terminal
uv run tools/ci_local.py
```

Like a hosted runner it starts from a fresh clone of your last commit: a file you forgot to commit is missing there too.

### Run it on the seeded defect and read the red run 5 min

```bash
# file: terminal
git switch seeded/overdue-boundary
uv run tools/ci_local.py          # no workflow file: the branch is older than your pipeline
git merge main                    # bring the pipeline onto the branch
uv run tools/ci_local.py          # red: read which test fails, and why
git diff main -- loans/metrics.py
```

### Push, and see the run on the hub 5 min

```bash
# file: terminal
git switch main
git push origin main
uv run ../../lab.py check 3.2
```

On a host with a runner, the push starts the pipeline: open its page and find the two steps. Do not push the seeded branch to `main`.

### ✱ Stretch

Push to the class host and compare the hosted run's log with the local one. Then make the pipeline run on two Python versions with a matrix, and check that both are allowed by `requires-python`.

## Check yourself

1. Why `uv sync --locked` in the pipeline and not `uv sync`?
2. The membership officer says "the tests pass on my laptop". What could make the runner disagree?
3. Why did the seeded branch have no pipeline until you merged main into it?

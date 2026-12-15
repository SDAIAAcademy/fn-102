---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.3.0"
lab: "2.3"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D2_3_lock_rebuild.html"
---

# Lab 2.3 · Lock and rebuild

Lock the dependencies and rebuild the environment from nothing in a fresh folder, then show that the report there matches byte for byte.

Day 2 · Session 3: Environments and lock files

### Goal

Replace the unpinned `requirements.txt` with declared dependencies, a pinned interpreter and a lock file, then prove it: rebuild the environment from nothing in a fresh clone and get the same report, byte for byte.

## What you need

- The workspace; this lab starts from the saved state `start/2.3` (both new columns merged)
- uv, and the network once (the package index)
- AI policy: tutor

### See what is unpinned 4 min

```bash
# file: terminal
uv run lab.py start 2.3
cd 2.3/loans-report
cat requirements.txt
uv pip compile requirements.txt     # what "tabulate" means today
```

The file says which package, never which version, nor which Python. On another day or another machine it can mean something else.

### Declare the dependencies and pin Python 6 min

```bash
# file: terminal
uv init --bare --name loans-report --python 3.12
uv python pin 3.12
uv add -r requirements.txt
uv add --dev pytest
git rm requirements.txt
cat pyproject.toml .python-version
```

Without `--python 3.12`, `uv init` takes the newest Python on your machine as the lower bound. In `scripts/run_report.sh` replace the `--with-requirements` line with `uv run python -m loans.report --month "$1"`.

### Lock, and read the lock file 4 min

```bash
# file: terminal
grep -A2 'name = "tabulate"' uv.lock
git add pyproject.toml uv.lock .python-version scripts
git commit -m "Declare the dependencies and lock them with uv"
bash scripts/run_report.sh 2026-10
```

`uv add` already wrote `uv.lock`: every package, its exact version and the hash of each file.

### Rebuild from nothing in a fresh clone 7 min

```bash
# file: terminal
git clone . ../fresh
cd ../fresh
uv sync --locked > ../install.log 2>&1
uv run --locked python -m loans.report --month 2026-10
```

`--locked` refuses to go on if the lock does not match `pyproject.toml`: a stale lock fails here, not on a colleague's laptop.

### Compare the outputs and keep the install log 4 min

```bash
# file: terminal
cmp output/report-2026-10.csv ../loans-report/output/report-2026-10.csv && echo same
tail -n 5 ../install.log
uv run ../../lab.py check 2.3
```

On the class host, a colleague's laptop is the better "second machine": push, and ask them to run the same three commands.

### ✱ Stretch

Export the lock for someone who uses pip: `uv export --format requirements.txt` (pinned, with hashes), or `uv export --format pylock.toml`, the standard lock format of PEP 751.

## Check yourself

1. What is the difference between `tabulate>=0.10.0` in `pyproject.toml` and `tabulate 0.10.0` in `uv.lock`?
2. When does `uv sync --locked` fail, and why is that useful?
3. Why is `.venv` not committed, while `uv.lock` is?

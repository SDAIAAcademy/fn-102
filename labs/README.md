# Command Line, Git and Reproducible Projects: labs

Twelve 25-minute labs for the SDAIA Academy course **FN-102 Command Line, Git and Reproducible
Projects (سطر الأوامر وGit والمشاريع القابلة لإعادة الإنتاج)**. Every lab works on the monthly loans
report of a public library network of six branch libraries (the case organisation), all of it
fictional. Each lab starts from its own saved starting point, so none depends on another.

The labs are done in a terminal. They need Git, a Bash shell (Git Bash on Windows) and uv, a
laptop processor and a network connection for the first install of packages. No model, no key,
no account is needed; the hosted steps (a pull request, a pipeline run, an issue) use the class
Git host when there is one, and a local hub and a local runner when there is not.

## Setup check (before Day 1)

```bash
git --version        # 2.40 or later
bash --version       # any Bash 4 or 5; on Windows, the one in Git Bash
uv --version         # 0.9 or later
git config user.name && git config user.email   # both must print something
```

## Quick start

```bash
git clone https://github.com/SDAIAAcademy/fn-102
cd fn-102
uv run labs/kit/setup.py          # builds the workspace beside the course, in library-labs
cd ../library-labs
uv run lab.py start 1.1           # a fresh folder 1.1/ from the tag start/1.1
cd 1.1/loans-report
```

Each lab page (opened from the course page or from the lab slide) gives the steps. When you are
done, from anywhere in the workspace:

```bash
uv run ../../lab.py check 1.1     # is the evidence of the lab there?
```

`lab.py start` refuses to throw work away: pass `--discard` to start a lab again. `setup.py
--to <folder>` puts the workspace somewhere else; `--force` builds the checkpoints again and
leaves your lab folders alone.

## The workspace

| In `library-labs/` | What it is |
|---|---|
| `checkpoints/` | The repository the kit builds: one branch and one tag `start/<lab>` per lab. You do not work in it |
| `lab.py` | `start <lab>`, `check <lab>`, `list` |
| `1.1/` to `3.4/` | One folder per lab you started. Labs with a remote also get `hub/loans-report.git`, a bare repository that stands for the class Git host |

The kit makes every commit with a fixed author and date, so commit ids are the same on every
machine and match the slides: `start/1.4` is `4f2ed48`.

## The labs

| Lab | What you do | Starts from | AI |
|---|---|---|---|
| 1.1 | Fix a drive path, a read-only output and a script tied to one folder | a folder, no history | tutor |
| 1.2 | Five questions over the loan logs, one pipeline each, saved as `counts.sh` | the logs | tutor |
| 1.3 | `git init`, an ignore file, the key into `.env`, five small commits | a folder, no history | tutor |
| 1.4 | Find and restore a deleted function; revert a bad commit | a repository with history | off for the first attempt |
| 2.1 | A branch, the overdue rate, a pull request, two review comments answered | repository and hub | tutor |
| 2.2 | Merge two colleagues' branches; resolve the conflict so both columns stay | repository and hub with two branches | off for the first attempt |
| 2.3 | `pyproject.toml`, `.python-version`, `uv.lock`; rebuild in a fresh clone | repository with `requirements.txt` | tutor |
| 2.4 | Audit six leaks; rotate the key; remove the key and a dump from history; a hook | a repository with a seeded history | tutor |
| 3.1 | Tests for the rates, including the empty month; fix the crash | repository with an empty test module | tutor |
| 3.2 | A workflow that installs from the lock file and runs the tests; green and red runs | repository with a seeded branch | tutor |
| 3.3 | Rebuild steps, a results table from one command, a change log, the tag v1.0.0 | repository | tutor |
| 3.4 | Rebuild the systems administrator's visits report from its README alone; one issue per failed step | a hub only | tutor |

"Tutor" means an assistant may explain a command or an error message; you type the commands.

## The case study

Synthetic and deterministic (`labs/_tools/prepare_data.py`, seed 102). No real person, library,
phone number or key: the catalogue key `CTLG-...` and the SMTP password in lab 2.4 are invented
and work nowhere.

| Part | Where | Contents |
|---|---|---|
| The report | `kit/sources.py`, `kit/project/` | `loans/load.py` reads the logs; `loans/metrics.py` computes the rates; `loans/report.py` writes the table |
| The logs | `kit/project/data/raw/` | August to October 2026: 3,580 events of six branches, with the problems the answer key lists |
| The lab states | `kit/states.py`, `kit/files/` | each lab's start as commits |
| The tools | `kit/tools/` | `ci_local.py` (a local runner), `check_readme.py`, `scan_secrets.py`, `keyservice.py` (a stand-in for the catalogue's key console) |
| The 3.4 project | `kit/visits/` | The systems administrator's visits report, with three planted failures |

People, by role: the head of branch services (reads the report), the analyst who built it, the
systems administrator (runs the Git host and the runner), the data protection officer, and the
membership officer and the circulation officer (colleagues whose changes meet in lab 2.2).

## Solutions

One Bash script per lab in `solutions/`. Each builds a workspace in a temporary folder (or in
`$LIBRARY_WS`), does the lab's steps, runs the lab's own check and ends with PASS.

```bash
bash labs/solutions/S2_1.sh       # one lab
bash labs/solutions/run_all.sh    # all twelve
```

`solutions/answer_key.md` lists every planted problem, the lab that finds it and the numbers
each solution prints. Lab 2.4 runs git-filter-repo through `uvx`, which fetches it from PyPI.

## Pre-work, practice, capstone and follow-up

`prework/README.md`: shell basics and a version-control tutorial, ending in the entry quiz.
`practice/history_graph.md`: a printed history graph and three described mistakes to annotate
with the commit to restore and the command to use, on paper and with AI off; the answers are in
`solutions/answer_key.md`.
`capstone/README.md`: the brief, the rubric, how the peer reproduction and the defence run, and
the follow-up task.

**Windows.** Use Git Bash for every command. If a tool fails with "The filename or extension is
too long", run `git config --global core.longpaths true`. Python prints Windows line endings:
compare its output with `diff --strip-trailing-cr`.

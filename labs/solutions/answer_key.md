# FN-102 answer key (for the trainer)

Every number below comes from `labs/_tools/prepare_data.py` (seed 102) and from the solution runs
(`bash labs/solutions/run_all.sh`, all twelve PASS). The kit's commit ids are fixed: start/1.4 is
`c755138` on every machine.

## The data

Three months of logs, `data/raw/loans-2026-08.log` to `-10.log`, `date|branch|event|item|member|due`.

| Month | Loans | BR01 | BR02 | BR03 | BR04 | BR05 | BR06 |
|---|---|---|---|---|---|---|---|
| 2026-08 | 613 | 146 | 94 | 117 | 85 | 62 | 109 |
| 2026-09 | 567 | 158 | 101 | 119 | 77 | 0 | 112 |
| 2026-10 | 640 | 156 | 102 | 112 | 87 | 65 | 118 |

October, per branch (loans / renewals / returns / late returns / members): BR01 156/33/159/31/79,
BR02 102/23/113/22/60, BR03 112/23/112/26/68, BR04 87/14/86/22/64, BR05 65/5/73/38/42,
BR06 118/29/112/19/71.

## Planted problems and where they are found

| Problem | Where | Found in |
|---|---|---|
| A drive path of one computer, `D:/LibraryShare/loans/raw` | `config/settings.ini` | Lab 1.1 (fault 1) |
| A read-only old output | `output/report-2026-10.csv` (made read-only by `lab.py start 1.1`) | Lab 1.1 (fault 2) |
| A script that only works from its own folder (`cd ..`) | `scripts/run_report.sh` | Lab 1.1 (fault 3) |
| A header row at the top of every log | all logs | Lab 1.2 (not a loan; questions 1 to 4 are not affected because the header has no `\|LOAN\|`) |
| Two comment lines per log from a terminal restart | all logs | Lab 1.2, question 5 |
| BR04 written `br04` before 15 September (134 lines in August, 77 in September) | August and September logs | Lab 1.2, question 3: without `tr`, BR04 splits into two rows |
| A RETURN line with a seventh field (`late fee waived`) | August, BR01 | Lab 1.2, question 5. The Python report rejects it, so August BR01 shows 59 returns where the generator logged 60 |
| A truncated line `2026-10-17\|BR06\|LOAN` | October | Lab 1.2, question 5; it has no trailing `\|` so `grep '\|LOAN\|'` does not count it |
| BR05 closed in September: no events at all | September | Lab 3.1 (the empty month); the September report crashes with ZeroDivisionError until 3.1 |
| Returns piled up when BR05 reopened | October, BR05 | The overdue rate of BR05 is 52.1% (38 of 73): a real effect of the closure, not a bug |
| The catalogue key `SNBL-7Hq2...` in `config/settings.ini` | the folder of 1.1 and 1.3; the history of 2.4 | Lab 1.3 (moved to `.env` before the first commit), lab 2.4 (rotated and removed) |
| The deleted `loans_per_member` | commit "Tidy the metrics module" (`0b35a88`) | Lab 1.4 |
| The wrong renewal rate (renewals over all events) | commit "Simplify the renewal rate" (`b99f2d3`): BR01 October shows 9.5% instead of 21.2% | Lab 1.4 |
| Two colleagues adding a column in the same lines | branches `feature/members-column`, `feature/returns-column` | Lab 2.2 |
| A return on the due day counted as overdue (`>=`) | branch `seeded/overdue-boundary` | Lab 3.2 (the test `test_return_on_the_due_day_is_on_time` fails) |

## Pipelines (Lab 1.2)

1. `grep -c '|LOAN|' data/raw/loans-2026-10.log` gives 640.
2. Loans per month: 613, 567, 640.
3. Loans per branch and month: 17 rows (BR05 has none in September).
4. The busiest branch-month: `158 2026-09|BR01`.
5. Malformed lines: 2.

Trap: `uniq -c` without `sort` counts runs of equal lines; on the October log it prints 178
rows in place of six.

## Lab by lab

- **1.1** After the three fixes, `bash scripts/run_report.sh 2026-10` runs from any folder; BR01
  has 156 loans. On Linux and macOS the stretch shows `Permission denied` for `./scripts/run_report.sh`
  until `chmod +x`; on Windows Git Bash the shebang is enough, so show it on a trainer's Linux shell.
- **1.2** As above. `set -e` with `grep -c` that finds nothing stops a script: grep exits with 1.
- **1.3** Five commits; `git status --ignored` lists `.env`, `exports/`, `output/`. Trap: a file
  committed before it was ignored stays tracked (`git rm --cached`).
- **1.4** `git log -S'def loans_per_member'` names `0b35a88`; `git show 0b35a88^:loans/metrics.py`
  holds the function. `git revert b99f2d3` restores 21.2%. Reverting the tidy commit would also
  throw away its docstrings and is wrong.
- **2.1** BR01 overdue rate 19.5% (31 of 159). Comment 1: `overdue_rate([])` returns None, shown n/a.
- **2.2** Conflicts in `loans/metrics.py` (two functions at the end of the file) and
  `loans/report.py` (the HEADER line and the cells). Keep both: Members 79, Returns 159 for BR01.
  Taking "theirs" for the whole file loses the Members column.
- **2.3** `uv init --bare --python 3.12` (without `--python` it takes the newest Python as the
  lower bound), `uv add -r requirements.txt`, `uv add --dev pytest`. The lock resolves tabulate
  0.10.0 and pytest 9.2.0 (November 2026). The fresh clone's report is byte for byte the same.
- **2.4** Six problems: the key in `config/settings.ini` (history only), the borrower export
  (158 rows, history only), `output/loans_all_months.csv` (2.1 MB), `logs/run-2026-10.log` (borrower records),
  `.env` (SMTP password, current tree), `scripts/run_report.sh` (`cd D:/LibraryShare/...`). The
  course scanner reports four lines (the key twice, the SMTP password, the export's phone header); the
  run log and the drive path are found by reading. Order: rotate, filter-repo, verify, hook,
  force-push. git-filter-repo removes the `origin` remote on purpose.
- **3.1** 7 test functions, 9 cases. Against start/3.1, 2 fail (empty month, n/a). After the fix,
  September BR05 shows n/a. `pytest` with no tests exits with 5.
- **3.2** The local run passes on main; on the seeded branch it needs main merged in first (the
  branch was opened before the pipeline existed), then fails at step 4.
- **3.3** The README table is the output of `uv run python -m loans.report --month 2026-10 --format markdown`;
  `tools/check_readme.py` says OK.
- **3.4** Three failed steps: step 2 (`uv sync --locked`: the lock is older than pyproject.toml,
  which gained python-dateutil), step 4 (`python visits/report.py`: ModuleNotFoundError; `-m` works),
  step 5 (BR03 shows 4,611, the README says 5,023). Step 3 passes. Running `uv run pytest`
  without `--frozen` after step 2 silently rewrites `uv.lock`: worth a fourth issue.

## Practice: the history graph (`labs/practice/history_graph.md`)

The three mistakes are described on the page; they are not seeded in the kit.

Reading: `2ee4598` has two parents and records that the branch was integrated, and by its message
which pull request it was; `3b3e3e7`, `fab8817` and `c8210ac` are the branch's commits, and the
review comments are on the host, not in Git; a shared commit is undone by a new commit, so the
mistake and its fix both stay readable and nobody's copy disagrees.

| Mistake | Commit | Command | Why |
|---|---|---|---|
| A | `f593423`, the commit to undo | `git revert f593423`, then push | a new commit applies the opposite change; later commits stay and others pull it normally. `git reset --hard 0b35a88` would drop nine later commits that everyone has |
| B | `2ee4598`, the last commit that still has the paragraph (`cb1c5ae`, where it was written, is right too) | `git show 2ee4598:README.md`, copy the paragraph back, commit, push | reverting the circulation officer's commit or restoring the whole file would also remove her troubleshooting section; a new commit with the paragraph keeps both |
| C | `2ee4598`, the commit to go back to | fix the staging, then `git commit --amend`; or `git reset --soft HEAD~1` and commit again | the commit is on one laptop only, so replacing it rewrites nobody else's history |

A full answer names the commit and the command for all three; "revert" for C, or "reset" for A,
is the misconception to discuss.

---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.3.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/slides/day3.html"
---

# Command Line, Git and Reproducible Projects

## Day 3: Test, automate, report

Tests, a pipeline on every push, a README of measured results and a reproduction

#### [day3#title] Test, automate, report

*SDAIA Academy · Command Line, Git and Reproducible Projects*

Day 3: Tests, a pipeline on every push, a README of measured results and a reproduction

Data & AI Foundations Track · 3 teaching days + capstone day · 4 sessions · 4 labs · FN-102

#### [day3#agenda] Test, automate, report

*Today*

- **Session 1 · Tests for calculations**: Unit tests for the rate functions with small synthetic records, including the empty month that crashes the report
- **Session 2 · Continuous integration**: A pipeline that installs from the lock file and runs the tests on every push, green on main and red on a defect
- **Session 3 · A README that reports results**: Rebuild steps a stranger can follow, a results table produced by one command, a change log and a tagged release
- **Session 4 · Reproduction from a README**: Following a README literally on a clean workspace, and filing issues another person can act on; the capstone brief

#### [day3#review-day2] The lock and pyproject.toml disagree

*Review of Day 2*

**Question:** The systems administrator added a package to `pyproject.toml`, committed, and forgot `uv lock`. The analyst runs `uv sync --locked` on a fresh clone. What happens?

- A. uv updates the lock and installs the new package
- B. uv installs the old lock and ignores the new package
- C. uv stops with an error: the lock needs to be updated
- D. uv falls back to requirements.txt

### Session 1: Tests for calculations

#### [day3#s1] Tests for calculations

*Session 1*

- Write unit tests that state an expected value
- Build small synthetic test data by hand
- Turn an edge case into a failing test before fixing it

Course map: Day 3 of 3, session 1 of 4

#### [day3#why-tests] A unit test checks one function on one small case, so a machine notices when its answer changes

*Catching a wrong rate*

```python
# file: tests/test_metrics.py
def test_renewal_rate_is_renewals_per_loan():
    events = [ev("LOAN", item=f"IT-{i}") for i in range(4)] + [ev("RENEW")]
    assert metrics.renewal_rate(events, "BR01") == 0.25
```

- **On commit ce47da9.** Renewals over all events: 1 of 5, so 0.2. The test fails.
- **After the revert.** 1 renewal over 4 loans: 0.25. The test passes.

#### [day3#small-synthetic-data] Build each test's records by hand, a handful at a time

*Test data you can check by eye*

```python
# file: tests/test_metrics.py
def ev(kind, day="2026-10-05", due="2026-10-26", branch="BR01", member="M-1", item="IT-1"):
    return Event(date.fromisoformat(day), branch, kind, item, member, date.fromisoformat(due))

def test_overdue_rate_counts_returns_after_the_due_date():
    events = [ev("RETURN", day="2026-10-20"), ev("RETURN", day="2026-10-28", item="IT-2")]
    assert metrics.overdue_rate(events, "BR01") == 0.5
```

- **Fast.** The 9 cases run in a few hundredths of a second.
- **Obvious.** One late of two: 0.5, no calculator needed.
- **Safe.** No real member, no file to keep private.

#### [day3#edge-cases] Test the edge cases, the inputs at the limits: empty, one, the boundary, the impossible

*Where calculations break*

| Edge | In the loans report | Expected |
| --- | --- | --- |
| Empty | BR05 in September: no events at all | no rate: None, shown as n/a |
| The boundary | a return on the due day | on time, not overdue |
| One | one loan, one member | 1.00 loans per member |
| Impossible | a renewal with no loan that month | a rate above 100%: decide and test it |

#### [day3#empty-month-crash] A branch with no loans stops the whole report

*An empty month*

```bash
# file: terminal
$ bash scripts/run_report.sh 2026-09
  File "loans/metrics.py", in renewal_rate
    return renewals / lent
ZeroDivisionError: division by zero
```

1. **1 · A failing test** `renewal_rate([], "BR05") is None`
2. **2 · The fix** return None when nothing was lent
3. **3 · Green** September runs; BR05 shows n/a

#### [day3#parametrize] parametrize runs the same test over a table of inputs and answers

*One test, several cases*

```python
# file: tests/test_metrics.py
@pytest.mark.parametrize("lent, borrowers, expected", [(4, 2, 2.0), (3, 3, 1.0), (5, 2, 2.5)])
def test_loans_per_member(lent, borrowers, expected):
    events = [ev("LOAN", item=f"IT-{i}", member=f"M-{i % borrowers}") for i in range(lent)]
    assert metrics.loans_per_member(events, "BR01") == expected
```

pytest reports each row as its own case: `test_loans_per_member[4-2-2.0]`. A failing row names itself.

#### [day3#running-pytest] The exit code is the verdict; the summary line says why

*Reading pytest's answer*

| You see | Exit code | Means |
| --- | --- | --- |
| `9 passed` | 0 | every case passed |
| `2 failed, 7 passed` | 1 | read each FAILED line: test name and error |
| `no tests ran` | 5 | nothing was collected: wrong folder or file name |

```bash
# file: terminal
uv run pytest -q                       # short output
uv run pytest -q -k empty_month        # only tests whose name matches
uv run pytest -x                       # stop at the first failure
```

#### [day3#checkpoint-1] Which test belongs in the unit tests?

*Checkpoint*

**Question:** You want a unit test that would catch the September crash. Which test is best?

- A. Run the report on the October log and check it does not crash
- B. Compare the printed September table with a saved copy
- C. Check that renewal_rate exists in loans.metrics
- D. Call renewal_rate with no events and expect None

#### [day3#lab-3-1] Tests for the rates

Lab 3.1 · 25 min

Write tests for the loan-rate functions on small synthetic records, including an empty month, and fix the crash the empty month exposes.

[Open the lab](https://sdaiaacademy.github.io/fn-102/labs/D3_1_rate_tests.html)

- [ ] Run pytest and read the empty test file (3 min)
- [ ] Tests for the renewal and overdue rates (7 min)
- [ ] One parametrized test over three cases (5 min)
- [ ] The empty month: a failing test, then the fix (7 min)
- [ ] Run everything and commit (3 min)
- [ ] ✱ Stretch: Add a test that the report's October loan total equals the count of Lab 1.2

### Session 2: Continuous integration

#### [day3#s2] Continuous integration

*Session 2*

- Read a workflow file: trigger, runner, steps
- Write a pipeline that installs from the lock file and runs the tests
- Read a failing run and find the failing test

Course map: Day 3 of 3, session 2 of 4

#### [day3#what-ci-does] On every push, a clean machine installs the project and runs the tests

*Checks a machine runs*

1. **Push** or a pull request
2. **Runner** a fresh machine, a fresh clone
3. **Steps** install from the lock; run the tests
4. **Verdict** green or red, on the commit and the request

This is continuous integration (CI); its chain of steps is called a pipeline too.

> **Why a clean machine.** It has only what is committed, so "works on my laptop" stops being a defence.

#### [day3#workflow-file] A workflow, the pipeline's recipe in a file, names the trigger, the machine and the steps

*The pipeline, written down*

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

#### [day3#ci-installs-from-lock] Install from the lock in CI, or you test a different environment

*The one line that ties Day 2 to Day 3*

- **uv sync.** Relocks if `pyproject.toml` changed: CI tests versions nobody committed, and a stale lock goes unnoticed.
- **uv sync --locked.** Installs exactly the committed lock, or stops: a forgotten `uv lock` turns the pipeline red.

> **The same rule elsewhere.** Poetry: `poetry install` refuses a lock out of sync. pip-tools: `pip-sync requirements.txt`.

#### [day3#local-runner] The local runner does what the hosted one does, from a fresh clone

*Running the pipeline before you push*

```bash
# file: terminal
$ uv run tools/ci_local.py
local run of .github/workflows/tests.yml on HEAD, 4 steps
[1] uses actions/checkout@v7: stood in for by this machine (fresh clone, uv on the path)
[2] uses astral-sh/setup-uv@v10: stood in for by this machine (fresh clone, uv on the path)
[3] run: uv sync --locked
[4] run: uv run pytest
PASS: every step succeeded
```

#### [day3#red-run] A red run names the step, the test and the line

*Reading a red run*

```diff
// file: git diff main -- loans/metrics.py
-    return sum(1 for e in returns if e.day > e.due) / len(returns)
+    return sum(1 for e in returns if e.day >= e.due) / len(returns)
```

```bash
# file: the run
[4] run: uv run pytest
FAILED tests/test_metrics.py::test_return_on_the_due_day_is_on_time
FAIL: step 4 exited with 1
```

> **Read before you rerun.** A red run is information. Rerunning until green hides a real bug or a flaky test, one that passes or fails by chance.

#### [day3#pipeline-on-the-branch] Why does an older branch get no pipeline run?

*An older branch*

1. **The branch starts** before tests.yml exists
2. **Local run** "no workflow file"
3. **git merge main** the pipeline arrives
4. **Run again** red, for the right reason

> **The workflow file is code.** A push runs the workflow found in the pushed commit, so a branch older than the file gets no run until main is merged into it. Hosts behave the same.

#### [day3#checkpoint-2] Green on the laptop, red in CI

*Checkpoint*

**Question:** The membership officer's tests pass on his laptop but the pipeline, which runs `uv sync --locked` and `uv run pytest`, is red at the install step. What is the most likely cause?

- A. He added a package to pyproject.toml and did not commit an updated uv.lock
- B. The runner is slower than his laptop
- C. The pipeline tested an older commit
- D. One of his tests is flaky

#### [day3#lab-3-2] A pipeline on every push

Lab 3.2 · 25 min

Add a pipeline that installs from the lock file and runs the tests on every push, run it on main and on a seeded defect, and read both results.

[Open the lab](https://sdaiaacademy.github.io/fn-102/labs/D3_2_ci_pipeline.html)

- [ ] Read a workflow file (4 min)
- [ ] Write tests.yml: checkout, uv, sync from the lock, pytest (7 min)
- [ ] Run it with the local runner (4 min)
- [ ] Run it on the seeded defect and read the red run (5 min)
- [ ] Push, and see the run on the hub (5 min)
- [ ] ✱ Stretch: Push to the class host and compare the hosted run with the local one

### Session 3: A README that reports results

#### [day3#s3] A README that reports results

*Session 3*

- Write rebuild steps that start from a clean clone
- Report a result together with the command that produced it
- Record a release in a change log and a tag

Course map: Day 3 of 3, session 3 of 4

#### [day3#readme-reader] A README is for the stranger who has to rebuild your numbers

*What the README is for*

> **The analyst's README today:** "Monthly loans per branch. Go to scripts and run run_report.sh with the month."

- **What it is.** Two sentences: what the project computes and for whom.
- **How to rebuild it.** From a clean clone, every command in order, with what each prints.
- **What it found.** The results, each with the command that produced it.

#### [day3#rebuild-steps] Start from nothing, and write every command you actually ran

*Rebuilding from nothing*

```markdown
<!-- file: README.md -->
## Rebuild it on a clean machine

You need Git and uv; uv installs Python 3.12 by itself.

    git clone <the repository's address> loans-report
    cd loans-report
    uv sync --locked
    uv run pytest
    uv run python -m loans.report --month 2026-10 --format markdown
```

#### [day3#results-with-command] A result is reported together with the command that produced it

*Results that can be checked*

```markdown
<!-- file: README.md -->
<!-- results: uv run python -m loans.report --month 2026-10 --format markdown -->
| Branch   | Loans   | Renewal rate   | Loans per member   | Overdue rate   | Members   | Returns   |
|----------|---------|----------------|--------------------|----------------|-----------|-----------|
| BR01     | 156     | 21.2%          | 1.97               | 19.5%          | 79        | 159       |
| BR05     | 65      | 7.7%           | 1.55               | 52.1%          | 42        | 73        |
```

Two of the six rows shown. A number without its command cannot be checked; with it, anyone can rerun it and a script can compare.

#### [day3#readme-goes-stale] A README table goes stale the moment the code or the data changes

*What goes wrong*

```bash
# file: terminal
$ uv run tools/check_readme.py
STALE: uv run python -m loans.report --month 2026-10 --format markdown
  line 3 of the README table: | BR01 | 156 | 21.9% ...
  the command prints:          | BR01 | 156 | 21.2% ...
```

- **Check it.** Run the checker before each release, or as a pipeline step.
- **Never retype.** Paste the command's output; a hand-copied table drifts.

#### [day3#changelog] A change log tells the report's readers what changed in each version

*What changed, for people*

```markdown
<!-- file: CHANGELOG.md -->
## [1.0.0]

### Added
- Overdue rate, members and returns columns.
- Tests for every rate, run on every push.

### Fixed
- A month with no loans at a branch no longer
  stops the report (BR05, September 2026).
```

- The commit log is for developers; the change log is for the head of branch services
- Grouped by Added, Fixed, Removed (Keep a Changelog)
- Versions as MAJOR.MINOR.PATCH: semantic versioning
- A renamed column is a major change for whoever reads the CSV

#### [day3#tagged-release] A tag gives one commit a permanent, readable name

*Naming the version you published*

```bash
# file: terminal
git tag -a v1.0.0 -m "Loans report 1.0.0"
git push origin main --tags
git log --oneline --decorate -n 1
git switch --detach v1.0.0     # rebuild exactly what was released
```

> **For the head of branch services.** "The October numbers come from v1.0.0" can be checked by anyone, next year, in one command.

#### [day3#checkpoint-3] Which README line lets a peer check the number?

*Checkpoint*

**Question:** Four versions of the same sentence in a README. Which one lets a peer reproduce the result?

- A. "BR01's overdue rate in October is 19.5%, as checked by the team."
- B. "BR01's overdue rate in October is 19.5% (see the screenshot)."
- C. "BR01's overdue rate in October is 19.5%: uv run python -m loans.report --month 2026-10, at v1.0.0."
- D. "BR01's overdue rate in October is 19.497%."

#### [day3#lab-3-3] Results with their command

Lab 3.3 · 25 min

Write the rebuild steps and a results table produced by one command, check the README against that command, and tag the first release.

[Open the lab](https://sdaiaacademy.github.io/fn-102/labs/D3_3_results_readme.html)

- [ ] Write the rebuild steps from a clean clone (6 min)
- [ ] Produce the results table with one command (5 min)
- [ ] Put the table and its command in the README (5 min)
- [ ] Check the README against the command (4 min)
- [ ] A change log entry and the tag v1.0.0 (5 min)
- [ ] ✱ Stretch: Write under the table the commit id the numbers came from

### Session 4: Reproduction from a README

#### [day3#s4] Reproduction from a README

*Session 4*

- Rebuild a project from its README alone
- Write an issue with the step, the command, the output and the expected result
- Plan the capstone repository against the rubric

Course map: Day 3 of 3, session 4 of 4

#### [day3#reproduction-is-the-test] A README is proven only when someone else rebuilds from it alone

*The last test of a project*

- **A clean workspace.** An empty folder, a clone, nothing from your own setup.
- **Literal steps.** Type what is written, not what you know was meant.
- **An issue per failure.** A short written report to the author, who fixes the README; not you, silently.

#### [day3#follow-literally] An expert's quiet workaround hides the defect from the author

*Why literally*

```bash
# file: README of the visits report, step 4
uv run python visits/report.py --month 2026-10
```

```bash
# file: what happens
    from visits.counts import totals
ModuleNotFoundError: No module named 'visits'
```

> **Recap.** A module is one Python file; `python -m` runs one by its dotted name from the project folder, so the project's own modules import.

You may know that `python -m visits.report` works. Use it to go on, and still file the issue: the next reader may not know.

#### [day3#good-issue] Step, command, what happened, what was promised

*An issue the author can act on*

```markdown
<!-- file: issues/01-install.md -->
# uv sync --locked fails: the lock file is out of date

Step: 2, "Install exactly what the lock file says"
Command:   uv sync --locked
What happened:
    error: The lockfile at `uv.lock` needs to be updated, but `--locked` was provided.
What the README says should happen: the packages install from the lock file.
Workaround: uv lock, then uv sync; but then I install versions nobody tested.
```

#### [day3#three-failed-steps] Three of five README steps failed on a clean workspace

*What a clean workspace finds*

| Step | Result | Cause |
| --- | --- | --- |
| 2 · `uv sync --locked` | failed | pyproject.toml gained a package; the lock was not updated |
| 3 · `uv run pytest` | passed | (and, without `--frozen`, silently rewrote `uv.lock`) |
| 4 · `python visits/report.py` | failed | run by path: the project's modules are not importable |
| 5 · compare the table | failed | BR03: 4,611 printed, 5,023 in the README |

#### [day3#checkpoint-4] Step 4 fails, and you know the fix

*Checkpoint*

**Question:** Reproducing the systems administrator's README, step 4 fails with `ModuleNotFoundError`. You know `python -m visits.report` works. What do you do?

- A. Use -m and move on; the step works now
- B. Use -m to go on, and file an issue with the command, the error and the workaround
- C. Edit the README on main yourself
- D. Stop the reproduction: the README is broken

#### [day3#lab-3-4] Rebuild from the README alone

Lab 3.4 · 25 min

Rebuild a supplied project from its README alone on a clean workspace and file an issue for each failed step.

[Open the lab](https://sdaiaacademy.github.io/fn-102/labs/D3_4_reproduce_readme.html)

- [ ] Clone into a clean workspace (3 min)
- [ ] Follow each step literally and log what happens (10 min)
- [ ] File one issue per failed step (8 min)
- [ ] Swap issues with a neighbour and confirm one (4 min)
- [ ] ✱ Stretch: Propose the fix for one issue as a branch with a pull request description

#### [day3#capstone-kickoff] Your own repository that a classmate rebuilds from its README

*Capstone kickoff*

- **Choose one.** Your own small project with synthetic or open data, or the loans report at v1.0.0 plus one new metric.
- **Submit a public repository with.** a lock file; tests in a pipeline, green on main and red on a seeded defect; one merged pull request with answered review; a README of measured results.

> **Public means published.** No key, no personal data, no large output in any commit: `git log --all -p` is read.

#### [day3#capstone-day-plan] Morning: reproduce a peer's repository. Afternoon: a ten-minute defence

*How the capstone day runs*

- **Peer reproduction.** Clone a classmate's link into an empty folder, follow the README, file an issue per failure. One round of fixes, then reproduce again.
- **The defence.** Four minutes on your repository and results, six minutes of live tasks the assessor chooses: an undo, and a conflict to resolve.

> **Tonight.** Make the repository public, push, and send the link; check that a fresh clone passes `uv sync --locked` and `uv run pytest`.

#### [day3#wrap-up] Three things from today

*Day 3 · What to keep*

- **Test the edges.** Small hand-made data; the empty month and the boundary; a test that can fail.
- **Every push, a clean machine.** Install from the lock, run the tests, read the red runs.
- **Numbers with their command.** A README a stranger follows to the same results, checked, tagged and reproduced.

#### [day3#next] Bring a public repository a stranger can rebuild

*Before the capstone day*

- Push your capstone repository and share the link with the trainer
- Clone it into an empty folder and follow your own README, literally
- Rehearse once: undo a commit with revert, merge a branch with a conflict

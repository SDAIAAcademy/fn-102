---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.7.1"
lab: "3.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D3_1_rate_tests.html"
---

# Lab 3.1 · Tests for the rates

Write tests for the loan-rate functions on small synthetic records, including an empty month, and fix the crash the empty month exposes.

Day 3 · Session 1: Tests for calculations

### Goal

Write tests for the rate functions on a handful of records written by hand, including the empty month that still stops the September report, and fix the crash the test exposes.

## What you need

- The workspace; this lab starts from the saved state `start/3.1`: the locked project with an empty `tests/test_metrics.py`
- pytest, already in the lock as a development dependency
- AI policy: tutor. An assistant may explain an assertion error; you write the tests

### Run pytest and read the empty test file 3 min

```bash
# file: terminal
uv run lab.py start 3.1
cd 3.1/loans-report
uv run pytest; echo "exit code $?"
bash scripts/run_report.sh 2026-09
```

pytest exits with 5 when it finds no test. The September report stops with `ZeroDivisionError`: BR05 was closed all month.

### Tests for the renewal and overdue rates 7 min

Build each test's data by hand, a few `Event`s, so that you know the answer before you run it:

```python
# file: tests/test_metrics.py
from datetime import date
from loans import metrics
from loans.load import Event

def ev(kind, day="2026-10-05", due="2026-10-26", branch="BR01", member="M-1", item="IT-1"):
    return Event(date.fromisoformat(day), branch, kind, item, member, date.fromisoformat(due))

def test_renewal_rate_is_renewals_per_loan():
    events = [ev("LOAN", item=f"IT-{i}") for i in range(4)] + [ev("RENEW")]
    assert metrics.renewal_rate(events, "BR01") == 0.25
```

Add one for the overdue rate with one late and one on-time return, and one for a return on the due day itself.

### One parametrized test over three cases 5 min

```python
# file: tests/test_metrics.py
import pytest

@pytest.mark.parametrize("lent, borrowers, expected", [(4, 2, 2.0), (3, 3, 1.0), (5, 2, 2.5)])
def test_loans_per_member(lent, borrowers, expected):
    events = [ev("LOAN", item=f"IT-{i}", member=f"M-{i % borrowers}") for i in range(lent)]
    assert metrics.loans_per_member(events, "BR01") == expected
```

### The empty month: a failing test, then the fix 7 min

```python
# file: tests/test_metrics.py
def test_an_empty_month_has_no_rates():
    assert metrics.loans([], "BR05") == 0
    assert metrics.renewal_rate([], "BR05") is None
    assert metrics.loans_per_member([], "BR05") is None
```

Run it and watch it fail. Then change `renewal_rate` and `loans_per_member` to return None when the branch lent nothing, and `two_places` to print n/a for None, as `percent` already does. Run again.

### Run everything and commit 3 min

```bash
# file: terminal
uv run pytest -q
bash scripts/run_report.sh 2026-09 | grep BR05
git add tests loans && git commit -m "Test the rate functions and give no rate for an empty month"
uv run ../../lab.py check 3.1
```

### ✱ Stretch

Add a test that reads the real October log and checks that the report's total of loans equals 640, the count of Lab 1.2. Is it a unit test? Where would you run it, and how often?

## Check yourself

1. Why build test data by hand instead of using the October log?
2. What did the failing test tell you that the crash in the report did not?
3. Which of your tests would have caught the "simplified" renewal rate of Day 1?

# Pull request: Add the overdue rate to the monthly report

## What changes

A new function, `overdue_rate`, in `loans/metrics.py`, and a column "Overdue rate" in the
report: the share of the month's returns that came back after their due date.

## Why

The head of branch services asked for it: the branch heads send reminder letters and want to see whether
they work. The rate is per return, so a branch that lends more is not penalised.

## How to check it

    uv run --with-requirements requirements.txt python -m loans.report --month 2026-10

BR01 shows 19.5% (31 of 159 returns late). September runs too, and BR05 shows n/a.

## Answers to the review

- Comment 1 (no returns): answered in "Show n/a when a branch had no returns".
- Comment 2 (column name, docstring): answered in "Name the column Overdue rate and say what counts as overdue".

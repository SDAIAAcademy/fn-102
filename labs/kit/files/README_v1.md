# Loans report

The monthly loans report of the Sanabel Public Library Network: loans, renewal rate, overdue rate,
loans per member, members and returns for each of the six branches. The logs in `data/raw` are
synthetic.

## Rebuild it on a clean machine

You need Git and uv; uv installs Python 3.12 by itself.

    git clone <the repository's address> loans-report
    cd loans-report
    uv sync --locked
    uv run pytest
    uv run python -m loans.report --month 2026-10 --format markdown

`uv sync --locked` stops if the lock file does not match `pyproject.toml`. The tests take a
second. The last command prints the table below.

## Results: October 2026

<!-- results: uv run python -m loans.report --month 2026-10 --format markdown -->
| Branch   | Loans   | Renewal rate   | Loans per member   | Overdue rate   | Members   | Returns   |
|----------|---------|----------------|--------------------|----------------|-----------|-----------|
| BR01     | 156     | 21.2%          | 1.97               | 19.5%          | 79        | 159       |
| BR02     | 102     | 22.5%          | 1.70               | 19.5%          | 60        | 113       |
| BR03     | 112     | 20.5%          | 1.65               | 23.2%          | 68        | 112       |
| BR04     | 87      | 16.1%          | 1.36               | 25.6%          | 64        | 86        |
| BR05     | 65      | 7.7%           | 1.55               | 52.1%          | 42        | 73        |
| BR06     | 118     | 24.6%          | 1.66               | 17.0%          | 71        | 112       |

Overdue rate: returns after the due date, per return. Loans per member: loans per member who
borrowed that month. `uv run tools/check_readme.py` checks that this table is what the command
prints today.

## Changes

See `CHANGELOG.md`. Releases are tagged: `git tag -l`.

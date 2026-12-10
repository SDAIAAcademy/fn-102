"""The versions of the loans report's two code files, composed from parts.

Each lab state uses one version of loans/metrics.py and one of loans/report.py. Writing them from
named parts keeps every version consistent with the others: a part changes in one place.
"""

from __future__ import annotations

# ---------------------------------------------------------------- loans/metrics.py

M_IMPORT = "from loans.load import Event\n"

M_DOC = '"""The rates of the monthly loans report. Every function takes the events of one month."""\n\n'

LOANS = '''

def loans(events: list[Event], branch: str) -> int:
    return sum(1 for e in events if e.branch == branch and e.kind == "LOAN")
'''

LOANS_DOC = '''

def loans(events: list[Event], branch: str) -> int:
    """How many items the branch lent."""
    return sum(1 for e in events if e.branch == branch and e.kind == "LOAN")
'''

RENEWAL = '''

def renewal_rate(events: list[Event], branch: str) -> float:
    renewals = sum(1 for e in events if e.branch == branch and e.kind == "RENEW")
    return renewals / loans(events, branch)
'''

RENEWAL_DOC = '''

def renewal_rate(events: list[Event], branch: str) -> float:
    """Renewals per loan."""
    renewals = sum(1 for e in events if e.branch == branch and e.kind == "RENEW")
    return renewals / loans(events, branch)
'''

RENEWAL_BAD = '''

def renewal_rate(events: list[Event], branch: str) -> float:
    """Renewals per loan."""
    renewals = sum(1 for e in events if e.branch == branch and e.kind == "RENEW")
    return renewals / len([e for e in events if e.branch == branch])
'''

RENEWAL_SAFE = '''

def renewal_rate(events: list[Event], branch: str) -> float | None:
    """Renewals per loan; None when the branch lent nothing that month."""
    lent = loans(events, branch)
    if lent == 0:
        return None
    renewals = sum(1 for e in events if e.branch == branch and e.kind == "RENEW")
    return renewals / lent
'''

LPM = '''

def loans_per_member(events: list[Event], branch: str) -> float:
    members = {e.member for e in events if e.branch == branch and e.kind == "LOAN"}
    return loans(events, branch) / len(members)
'''

LPM_DOC = '''

def loans_per_member(events: list[Event], branch: str) -> float:
    """Loans per member who borrowed at least once."""
    members = {e.member for e in events if e.branch == branch and e.kind == "LOAN"}
    return loans(events, branch) / len(members)
'''

LPM_SAFE = '''

def loans_per_member(events: list[Event], branch: str) -> float | None:
    """Loans per member who borrowed at least once; None when nobody borrowed."""
    members = {e.member for e in events if e.branch == branch and e.kind == "LOAN"}
    if not members:
        return None
    return loans(events, branch) / len(members)
'''

OVERDUE_1 = '''

def overdue_rate(events: list[Event], branch: str) -> float:
    returns = [e for e in events if e.branch == branch and e.kind == "RETURN"]
    return sum(1 for e in returns if e.day > e.due) / len(returns)
'''

OVERDUE_2 = '''

def overdue_rate(events: list[Event], branch: str) -> float | None:
    returns = [e for e in events if e.branch == branch and e.kind == "RETURN"]
    if not returns:
        return None
    return sum(1 for e in returns if e.day > e.due) / len(returns)
'''

OVERDUE = '''

def overdue_rate(events: list[Event], branch: str) -> float | None:
    """Returns made after the due date, per return; a return on the due day is on time.

    None when the branch had no returns that month.
    """
    returns = [e for e in events if e.branch == branch and e.kind == "RETURN"]
    if not returns:
        return None
    return sum(1 for e in returns if e.day > e.due) / len(returns)
'''

OVERDUE_SEEDED = OVERDUE.replace("e.day > e.due", "e.day >= e.due")

MEMBERS = '''

def active_members(events: list[Event], branch: str) -> int:
    """Members who borrowed at least once."""
    return len({e.member for e in events if e.branch == branch and e.kind == "LOAN"})
'''

RETURNS = '''

def returns(events: list[Event], branch: str) -> int:
    """How many items came back to the branch."""
    return sum(1 for e in events if e.branch == branch and e.kind == "RETURN")
'''

PERCENT = '''

def percent(rate: float) -> str:
    return f"{rate:.1%}"


def two_places(value: float) -> str:
    return f"{value:.2f}"
'''

PERCENT_SAFE = '''

def percent(rate: float | None) -> str:
    """A rate as a percentage with one decimal; n/a when there is no rate."""
    return "n/a" if rate is None else f"{rate:.1%}"


def two_places(value: float) -> str:
    return f"{value:.2f}"
'''

PERCENT_ALL_SAFE = '''

def percent(rate: float | None) -> str:
    """A rate as a percentage with one decimal; n/a when there is no rate."""
    return "n/a" if rate is None else f"{rate:.1%}"


def two_places(value: float | None) -> str:
    """A number with two decimals; n/a when there is none."""
    return "n/a" if value is None else f"{value:.2f}"
'''


def metrics(version: str) -> str:
    """loans/metrics.py at one point of the history."""
    parts = {
        "m1": [M_IMPORT, LOANS, RENEWAL, LPM, PERCENT],
        "tidy": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_DOC, PERCENT],
        "bad": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_BAD, PERCENT],
        "restored": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_BAD, LPM_DOC, PERCENT],
        "fixed14": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_DOC, LPM_DOC, PERCENT],
        "overdue1": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_DOC, LPM_DOC, OVERDUE_1, PERCENT],
        "overdue2": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_DOC, LPM_DOC, OVERDUE_2, PERCENT_SAFE],
        "overdue": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_DOC, LPM_DOC, OVERDUE, PERCENT_SAFE],
        "members": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_DOC, LPM_DOC, OVERDUE, PERCENT_SAFE, MEMBERS],
        "returns": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_DOC, LPM_DOC, OVERDUE, PERCENT_SAFE, RETURNS],
        "merged": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_DOC, LPM_DOC, OVERDUE, PERCENT_SAFE, MEMBERS, RETURNS],
        "safe": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_SAFE, LPM_SAFE, OVERDUE, PERCENT_ALL_SAFE, MEMBERS, RETURNS],
        "seeded": [M_DOC, M_IMPORT, LOANS_DOC, RENEWAL_SAFE, LPM_SAFE, OVERDUE_SEEDED, PERCENT_ALL_SAFE, MEMBERS, RETURNS],
    }[version]
    return "".join(parts)


# ---------------------------------------------------------------- loans/report.py

CELLS = {
    "Branch": "b",
    "Loans": "str(metrics.loans(events, b))",
    "Renewal rate": "metrics.percent(metrics.renewal_rate(events, b))",
    "Overdue rate": "metrics.percent(metrics.overdue_rate(events, b))",
    "Loans per member": "metrics.two_places(metrics.loans_per_member(events, b))",
    "Members": "str(metrics.active_members(events, b))",
    "Returns": "str(metrics.returns(events, b))",
}

COLUMNS = {
    "m1": ["Branch", "Loans", "Renewal rate", "Loans per member"],
    "tidy": ["Branch", "Loans", "Renewal rate"],
    "overdue1": ["Branch", "Loans", "Renewal rate", "Loans per member", "Overdue"],
    "overdue": ["Branch", "Loans", "Renewal rate", "Loans per member", "Overdue rate"],
    "members": ["Branch", "Loans", "Renewal rate", "Loans per member", "Overdue rate", "Members"],
    "returns": ["Branch", "Loans", "Renewal rate", "Loans per member", "Overdue rate", "Returns"],
    "merged": ["Branch", "Loans", "Renewal rate", "Loans per member", "Overdue rate", "Members", "Returns"],
}

REPORT = '''"""The monthly loans report: one row per branch.

    python -m loans.report --month 2026-10      writes output/report-2026-10.csv
@@FORMATDOC@@"""

from __future__ import annotations

import argparse
import configparser
import csv
import os
from pathlib import Path

from tabulate import tabulate

from loans import load, metrics

ROOT = Path(__file__).resolve().parents[1]
HEADER = @@HEADER@@


def settings() -> configparser.ConfigParser:
    config = configparser.ConfigParser()
    config.read(ROOT / "config" / "settings.ini", encoding="utf-8")
    return config


def data_dir() -> Path:
    """LOANS_DATA_DIR when it is set, otherwise data_dir of config/settings.ini, relative to the project."""
    folder = os.environ.get("LOANS_DATA_DIR") or settings().get("paths", "data_dir", fallback="data/raw")
    return ROOT / folder


def branches() -> list[str]:
    with (ROOT / "data" / "branches.csv").open(encoding="utf-8") as f:
        return [row["code"] for row in csv.DictReader(f)]


def rows(events: list[load.Event]) -> list[list[str]]:
    table = []
    for b in branches():
        table.append([
@@CELLS@@
        ])
    return table


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="The monthly loans report")
    parser.add_argument("--month", required=True, help="YYYY-MM")
@@FORMATARG@@    args = parser.parse_args(argv)
    table = rows(load.read_month(data_dir(), args.month))
@@FORMATRUN@@    out = ROOT / "output" / f"report-{args.month}.csv"
    out.parent.mkdir(exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\\n").writerows([HEADER, *table])
    print(tabulate(table, headers=HEADER, disable_numparse=True))
    print(f"wrote output/report-{args.month}.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''

FORMATDOC = "    python -m loans.report --month 2026-10 --format markdown  prints the table as Markdown\n"
FORMATARG = '    parser.add_argument("--format", choices=["csv", "markdown"], default="csv")\n'
FORMATRUN = '''    if args.format == "markdown":
        print(tabulate(table, headers=HEADER, tablefmt="github", disable_numparse=True))
        return 0
'''


def report(columns: str, markdown: bool = True) -> str:
    """loans/report.py with one set of columns, with or without the --format option."""
    names = COLUMNS[columns]
    cells = "\n".join(f"            {CELLS['Overdue rate' if n == 'Overdue' else n]}," for n in names)
    text = REPORT.replace("@@HEADER@@", "[" + ", ".join(f'"{n}"' for n in names) + "]")
    text = text.replace("@@CELLS@@", cells)
    text = text.replace("@@FORMATDOC@@", FORMATDOC if markdown else "")
    text = text.replace("@@FORMATARG@@", FORMATARG if markdown else "")
    text = text.replace("@@FORMATRUN@@", FORMATRUN if markdown else "")
    return text

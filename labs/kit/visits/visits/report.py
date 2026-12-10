"""Visits per branch for one month.

    python -m visits.report --month 2026-10
"""

from __future__ import annotations

import argparse
from pathlib import Path

from tabulate import tabulate

from visits.counts import totals

ROOT = Path(__file__).resolve().parents[1]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Visits per branch")
    parser.add_argument("--month", required=True, help="YYYY-MM")
    args = parser.parse_args(argv)
    counts = totals(ROOT / "data" / f"gate_counts_{args.month}.csv")
    print(tabulate([[b, f"{v:,}"] for b, v in counts.items()], headers=["Branch", "Visits"],
                   tablefmt="github", disable_numparse=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

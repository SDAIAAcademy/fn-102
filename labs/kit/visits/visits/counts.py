"""Read the daily gate counts and add them up per branch."""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path


def totals(path: Path) -> dict[str, int]:
    """Visits per branch over every day in the file."""
    out: dict[str, int] = defaultdict(int)
    with Path(path).open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            out[row["branch"]] += int(row["visits"])
    return dict(sorted(out.items()))

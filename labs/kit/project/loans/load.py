"""Read the branch loan logs: one event per line, date|branch|event|item|member|due."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path

EVENTS = {"LOAN", "RENEW", "RETURN"}


@dataclass(frozen=True)
class Event:
    day: date
    branch: str
    kind: str
    item: str
    member: str
    due: date


def parse_line(line: str) -> Event | None:
    """One log line as an Event; None for the header, a comment or a malformed line."""
    line = line.strip()
    if not line or line.startswith("#") or line.startswith("date|"):
        return None
    parts = line.split("|")
    if len(parts) != 6 or parts[2] not in EVENTS:
        return None
    try:
        return Event(date.fromisoformat(parts[0]), parts[1].upper(), parts[2],
                     parts[3], parts[4], date.fromisoformat(parts[5]))
    except ValueError:
        return None


def read_month(data_dir: Path, month: str) -> list[Event]:
    """Every well-formed event of one month, from data_dir/loans-<month>.log."""
    path = Path(data_dir) / f"loans-{month}.log"
    with path.open(encoding="utf-8") as f:
        return [e for e in map(parse_line, f) if e is not None]

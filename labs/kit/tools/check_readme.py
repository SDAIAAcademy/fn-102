# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Check that every results table in README.md is what its command prints today.

    uv run tools/check_readme.py

A results table is marked by the line before it, which names the command that produced it:

    <!-- results: uv run python -m loans.report --month 2026-10 --format markdown -->
    | Branch | Loans | ...

The table runs to the first blank line. The check runs each command from the project folder and
compares the lines; it prints the first difference and exits with 1 when any table is stale.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

MARK = re.compile(r"^<!--\s*results:\s*(.+?)\s*-->\s*$")


def tables(text: str) -> list[tuple[str, list[str]]]:
    lines = text.splitlines()
    found = []
    for i, line in enumerate(lines):
        m = MARK.match(line.strip())
        if m:
            body = []
            for row in lines[i + 1:]:
                if not row.strip():
                    break
                body.append(row.rstrip())
            found.append((m.group(1), body))
    return found


def main() -> int:
    root = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip())
    found = tables((root / "README.md").read_text(encoding="utf-8"))
    if not found:
        print("no results table: mark one with <!-- results: <command> --> on the line before it")
        return 1
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    stale = 0
    for command, body in found:
        done = subprocess.run(command, shell=True, cwd=root, capture_output=True, text=True, encoding="utf-8", env=env)
        printed = [l.rstrip() for l in done.stdout.splitlines() if l.strip()]
        if done.returncode != 0:
            print(f"FAIL: {command} exited with {done.returncode}\n{done.stderr.strip()}")
            stale += 1
        elif printed != body:
            stale += 1
            for n, (a, b) in enumerate(zip(body + [""] * len(printed), printed + [""] * len(body)), 1):
                if a != b:
                    print(f"STALE: {command}\n  line {n} of the README table: {a}\n  the command prints:          {b}")
                    break
        else:
            print(f"OK: {command} ({len(body)} lines)")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())

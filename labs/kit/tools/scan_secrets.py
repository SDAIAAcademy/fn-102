# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""A small secret and personal-data scanner for the loans report. Prints findings with the secret redacted.

    uv run tools/scan_secrets.py --staged    what is about to be committed (use it in a pre-commit hook)
    uv run tools/scan_secrets.py --tree      every tracked file as it is now
    uv run tools/scan_secrets.py --history   every line ever added, on every branch

Rules: the catalogue service's keys (SNBL-...), password, secret, token and api_key settings with a
value, private key blocks, a CSV header with a phone column (borrower records), and a file over
1 MB (outputs and dumps). Exit code 1 when anything is found. Tools such as gitleaks do the same
job with hundreds of rules; this one is short enough to read.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys

RULES = [
    ("catalogue key", re.compile(r"SNBL-[A-Za-z0-9]{16,}")),
    ("credential setting", re.compile(r"(?i)(password|passwd|secret|token|api_key)\s*[=:]\s*(?![\s\"']*$)(?!<)(?!\$)\S+")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("personal data (phone column)", re.compile(r"(?i)^[\w,]*\bphone\b[\w,]*$")),
]
LIMIT = 1_000_000


def git(*args: str) -> str:
    return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stdout


def redact(text: str) -> str:
    return re.sub(r"(SNBL-[A-Za-z0-9]{2})[A-Za-z0-9]+", r"\1****", re.sub(r"([=:]\s*\S{2})\S+", r"\1****", text))


def scan_lines(where: str, lines) -> list[str]:
    found = []
    for n, line in lines:
        for name, rule in RULES:
            if rule.search(line):
                found.append(f"{where}:{n}: {name}: {redact(line.strip())[:80]}")
    return found


def diff_findings(patch: str, label) -> list[str]:
    found, path, n = [], "?", 0
    commit = ""
    for line in patch.splitlines():
        if line.startswith("commit "):
            commit = line.split()[1][:7]
        elif line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else line[4:]
        elif line.startswith("@@"):
            m = re.search(r"\+(\d+)", line)
            n = int(m.group(1)) - 1 if m else 0
        elif line.startswith("+") and not line.startswith("+++"):
            n += 1
            found += scan_lines(label(commit, path), [(n, line[1:])])
        elif not line.startswith("-"):
            n += 1
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan for secrets and personal data")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--staged", action="store_true")
    mode.add_argument("--tree", action="store_true")
    mode.add_argument("--history", action="store_true")
    args = parser.parse_args()
    found: list[str] = []
    if args.staged:
        found = diff_findings(git("diff", "--cached", "-U0", "--no-color"), lambda c, p: p)
        for name in git("diff", "--cached", "--name-only", "--diff-filter=AM").split("\n"):
            if name.strip():
                size = int(git("cat-file", "-s", f":{name}") or 0)
                if size > LIMIT:
                    found.append(f"{name}: a file of {size:,} bytes: outputs and dumps stay out of the repository")
    elif args.tree:
        for name in git("ls-files").splitlines():
            try:
                with open(name, encoding="utf-8", errors="replace") as f:
                    text = f.read()
            except OSError:
                continue
            if len(text.encode("utf-8")) > LIMIT:
                found.append(f"{name}: a file over 1 MB: outputs and dumps stay out of the repository")
                continue
            found += scan_lines(name, enumerate(text.splitlines(), 1))
    else:
        found = diff_findings(git("log", "--all", "-p", "-U0", "--no-color", "--format=commit %H"), lambda c, p: f"{c} {p}")
    for f in found:
        print(f)
    print(f"{len(found)} finding(s)" if found else "nothing found")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())

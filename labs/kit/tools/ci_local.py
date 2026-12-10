# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Run the steps of the project's workflow file on this machine, the way a runner would.

    uv run tools/ci_local.py                  # the commit you are on
    uv run tools/ci_local.py --ref <branch>   # another branch or commit

Like a hosted runner it starts from a fresh clone of the commit, so a file that was never
committed is missing here too. It reads .forgejo/workflows/*.yml, then .github/workflows/*.yml,
and runs every "run:" step in order with Bash; a "uses:" step is replaced by what this machine
already has (the clone stands for the checkout, the uv on your path for setup-uv). The first
failing step stops the run, and the exit code says whether the run passed.
"""

from __future__ import annotations

import argparse
import os
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path


def workflow(root: Path) -> Path:
    for folder in (".forgejo/workflows", ".github/workflows"):
        files = sorted((root / folder).glob("*.y*ml"))
        if files:
            return files[0]
    raise SystemExit("no workflow file in .forgejo/workflows or .github/workflows")


def steps(text: str) -> list[tuple[str, str]]:
    """The steps of the first job as (kind, value): ("uses", "actions/checkout@v7") or ("run", "uv sync --locked")."""
    out: list[tuple[str, str]] = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        raw = lines[i]
        line = raw.strip()
        if line.startswith("- "):
            line = line[2:].strip()
        for kind in ("uses", "run"):
            if line.startswith(kind + ":"):
                value = line[len(kind) + 1:].strip()
                if kind == "run" and value in ("|", ">"):
                    indent = len(raw) - len(raw.lstrip())
                    block = []
                    i += 1
                    while i < len(lines) and (not lines[i].strip() or len(lines[i]) - len(lines[i].lstrip()) > indent):
                        block.append(lines[i].strip())
                        i += 1
                    i -= 1
                    value = "\n".join(b for b in block if b)
                out.append((kind, value.strip("'\"")))
        i += 1
    return out


def bash() -> str:
    """Bash from the path; on Windows the one that comes with Git, never the Linux subsystem's launcher."""
    found = shutil.which("bash")
    if os.name == "nt" and (not found or "system32" in found.lower()):
        git = Path(shutil.which("git") or "")
        for candidate in (git.parent.parent / "bin" / "bash.exe", git.parent.parent / "usr" / "bin" / "bash.exe"):
            if candidate.exists():
                return str(candidate)
    if not found:
        raise SystemExit("no bash on the path")
    return found


def remove(path: Path) -> None:
    def retry(function, name, _):
        os.chmod(name, stat.S_IWRITE)
        function(name)
    shutil.rmtree(path, onerror=retry)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the workflow's steps locally")
    parser.add_argument("--ref", default="HEAD", help="the branch or commit to run (default: HEAD)")
    args = parser.parse_args()
    root = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip())
    commit = subprocess.run(["git", "rev-parse", "--short", args.ref], cwd=root, capture_output=True, text=True)
    if commit.returncode != 0:
        raise SystemExit(f"no such branch or commit: {args.ref}")
    sha = commit.stdout.strip()
    work = Path(tempfile.mkdtemp(prefix="ci-"))
    try:
        clone = work / "repo"
        subprocess.run(["git", "clone", "--quiet", "--no-local", "-c", "core.autocrlf=false", str(root), str(clone)], check=True)
        subprocess.run(["git", "checkout", "--quiet", "--detach", sha], cwd=clone, check=True)
        flow = workflow(clone)
        todo = steps(flow.read_text(encoding="utf-8"))
        print(f"local run of {flow.relative_to(clone).as_posix()} on {args.ref} ({sha}), {len(todo)} steps")
        env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "UV_PROJECT_ENVIRONMENT")}
        for n, (kind, value) in enumerate(todo, 1):
            if kind == "uses":
                print(f"[{n}] uses {value}: stood in for by this machine (fresh clone, uv on the path)")
                continue
            print(f"[{n}] run: {value.splitlines()[0]}")
            done = subprocess.run([bash(), "-e", "-c", value], cwd=clone, env=env)
            if done.returncode != 0:
                print(f"FAIL: step {n} exited with {done.returncode}")
                return 1
        print("PASS: every step succeeded")
        return 0
    finally:
        remove(work)


if __name__ == "__main__":
    sys.exit(main())

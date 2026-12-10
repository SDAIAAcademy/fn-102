# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Build the lab workspace of the course: the checkpoints repository and the lab tool.

    uv run labs/kit/setup.py                 # into a folder named sanabel-labs beside the course
    uv run labs/kit/setup.py --to <folder>   # somewhere else
    uv run labs/kit/setup.py --force         # build the checkpoints again (your lab folders stay)

The workspace holds:

    checkpoints/   a repository with one branch and one tag start/<lab> per lab
    lab.py         start a lab (uv run lab.py start 1.1) and check it (uv run lab.py check 1.1)

Python standard library and git only. Every commit has a fixed author and date, so the commit
ids are the same on every machine and match the slides.
"""

from __future__ import annotations

import argparse
import os
import shutil
import stat
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

KIT = Path(__file__).resolve().parent
sys.path.insert(0, str(KIT))

import sources  # noqa: E402
import states  # noqa: E402

FIRST_DAY = datetime(2026, 9, 1, 9, 0)
COPIED = ["lab.py", "states.py", "reference.json", "tools/keyservice.py"]


def git(repo: Path, *args: str, env: dict[str, str] | None = None, check: bool = True) -> str:
    done = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, encoding="utf-8", env=env)
    if check and done.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed:\n{done.stdout}{done.stderr}")
    return done.stdout.strip()


def stamp_env(author: str, when: datetime) -> dict[str, str]:
    stamp = when.strftime("%Y-%m-%dT%H:%M:%S+03:00")
    mail = states.MAILS[author]
    return dict(os.environ, GIT_AUTHOR_NAME=author, GIT_AUTHOR_EMAIL=mail, GIT_AUTHOR_DATE=stamp,
                GIT_COMMITTER_NAME=author, GIT_COMMITTER_EMAIL=mail, GIT_COMMITTER_DATE=stamp)


def remove(path: Path) -> None:
    if path.is_dir():
        shutil.rmtree(path, onerror=lambda f, p, _: (os.chmod(p, stat.S_IWRITE), f(p)))
    elif path.exists():
        os.chmod(path, stat.S_IWRITE)
        path.unlink()


def copy_tree(source: Path, target: Path) -> None:
    for file in sorted(source.rglob("*")):
        if file.is_file() and "__pycache__" not in file.parts:
            out = target / file.relative_to(source)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(file.read_bytes())


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def big_file(path: Path) -> None:
    """About 2 MB of made-up output rows, the same bytes every time."""
    rows, x, size = ["month,branch,item,member,event"], 102, 0
    while size < 2_100_000:
        x = (1103515245 * x + 12345) % 2**31
        rows.append(f"2026-{8 + x % 3:02d},BR0{1 + x % 6},IT-{x % 999999:06d},M-{10001 + x % 600},{('LOAN', 'RENEW', 'RETURN')[x % 3]}")
        size += len(rows[-1]) + 1
    write(path, "\n".join(rows) + "\n")


def apply(repo: Path, op: tuple) -> None:
    kind = op[0]
    if kind == "tree":
        source, _, target = op[1].partition(":")
        copy_tree(KIT / source, repo / target if target else repo)
    elif kind == "file":
        out = repo / op[1]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes((KIT / op[2]).read_bytes())
    elif kind == "text":
        write(repo / op[1], op[2])
    elif kind == "rm":
        remove(repo / op[1])
    elif kind == "code" and op[1] == "metrics":
        write(repo / "loans" / "metrics.py", sources.metrics(op[2]))
    elif kind == "code" and op[1] == "report":
        write(repo / "loans" / "report.py", sources.report(op[2], op[3]))
    elif kind == "big":
        big_file(repo / op[1])
    else:
        raise SystemExit(f"unknown operation {op}")


def clear_tree(repo: Path) -> None:
    for child in repo.iterdir():
        if child.name != ".git":
            remove(child)


def build(target: Path) -> Path:
    repo = target / "checkpoints"
    repo.mkdir(parents=True)
    git(repo, "init", "-q", "-b", "start")
    for key, value in (("core.autocrlf", "false"), ("core.longpaths", "true"), ("commit.gpgsign", "false"),
                       ("tag.gpgsign", "false"), ("advice.detachedHead", "false"), ("merge.conflictStyle", "merge"),
                       ("user.name", "Kit"), ("user.email", "kit@sanabel.example")):
        git(repo, "config", key, value)
    for number, (name, (parent, commits)) in enumerate(states.BRANCHES.items()):
        if parent.startswith("orphan:"):
            git(repo, "switch", "-q", "--orphan", name)
            clear_tree(repo)
        else:
            git(repo, "switch", "-q", "-c", name, parent)
        for step, commit in enumerate(commits):
            when = FIRST_DAY + timedelta(days=3 * number, hours=step)
            if commit[0] == "merge":
                _, author, branch, message, ops = commit
                env = stamp_env(author, when)
                git(repo, "merge", "-q", "--no-ff", "--no-commit", branch, env=env, check=False)
                for op in ops:
                    apply(repo, op)
                git(repo, "add", "-A")
                git(repo, "commit", "-q", "--no-verify", "-m", message, env=env)
            elif commit[0] == "revert":
                _, author, text = commit
                sha = git(repo, "log", "-1", "--format=%H", "--fixed-strings", f"--grep={text}")
                git(repo, "revert", "--no-edit", sha, env=stamp_env(author, when))
            else:
                author, message, ops = commit
                for op in ops:
                    apply(repo, op)
                git(repo, "add", "-A")
                git(repo, "commit", "-q", "--no-verify", "--allow-empty", "-m", message, env=stamp_env(author, when))
        for lab, branch in states.LABS.items():
            if branch == name:
                git(repo, "tag", f"start/{lab}")
        if name in states.TAGS:
            tag, message = states.TAGS[name]
            git(repo, "tag", "-a", tag, "-m", message, env=stamp_env(states.ANALYST, when))
    git(repo, "switch", "-q", "lab/1.1")
    return repo


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the lab workspace")
    parser.add_argument("--to", type=Path, default=KIT.parents[2] / "sanabel-labs", help="the workspace folder")
    parser.add_argument("--force", action="store_true", help="build the checkpoints repository again")
    args = parser.parse_args()
    target = args.to.resolve()
    if (target / "checkpoints").exists():
        if not args.force:
            raise SystemExit(f"{target / 'checkpoints'} exists. Pass --force to build it again; your lab folders stay.")
        remove(target / "checkpoints")
    target.mkdir(parents=True, exist_ok=True)
    repo = build(target)
    for name in COPIED:
        shutil.copyfile(KIT / name, target / Path(name).name)
    tags = git(repo, "tag", "-l", "start/*").split()
    print(f"workspace: {target}")
    print(f"checkpoints: {len(tags)} lab starts; lab 1.4 starts at {git(repo, 'rev-parse', '--short', 'start/1.4')}")
    print("next:  cd into the workspace, then  uv run lab.py start 1.1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

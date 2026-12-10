# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Start a lab from its tagged checkpoint, and check it when you are done.

    uv run lab.py start 1.4        a fresh folder 1.4/ from the tag start/1.4
    uv run lab.py start 1.4 --discard   throw the old 1.4/ folder away first
    uv run lab.py check 1.4        is the evidence of the lab there?
    uv run lab.py list             the labs and their folders

Run it from the workspace folder (sanabel-labs), or from anywhere as  uv run <path>/lab.py .
Every lab gets its own folder, so no lab depends on another. Labs that use a remote get a hub
beside the repository (1.4/hub/loans-report.git) that stands for the class Git host.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import states  # noqa: E402

CHECKPOINTS = HERE / "checkpoints"
REF = json.loads((HERE / "reference.json").read_text(encoding="utf-8"))
KEY = "SNBL-7Hq2Vx9Lm4Rt8Wc3Nb6Kp1Zd"
WINDOWS = os.name == "nt"


# ------------------------------------------------------------------ helpers

def run(args: list[str], cwd: Path, env: dict | None = None, check: bool = False) -> subprocess.CompletedProcess:
    done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          env=env or clean_env())
    if check and done.returncode != 0:
        raise SystemExit(f"{' '.join(args)} failed:\n{done.stdout}{done.stderr}")
    return done


def clean_env() -> dict:
    return {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "UV_PROJECT_ENVIRONMENT")}


def git(cwd: Path, *args: str, check: bool = True) -> str:
    return run(["git", *args], cwd, check=check).stdout.strip()


def bash() -> str:
    found = shutil.which("bash")
    if WINDOWS and (not found or "system32" in found.lower()):
        root = Path(shutil.which("git") or "").parent.parent
        for candidate in (root / "bin" / "bash.exe", root / "usr" / "bin" / "bash.exe"):
            if candidate.exists():
                return str(candidate)
    return found or "bash"


def remove(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path, onerror=lambda f, p, _: (os.chmod(p, stat.S_IWRITE), f(p)))


def lab_dir(lab: str) -> Path:
    return HERE / lab


class Report:
    def __init__(self, lab: str):
        self.lab, self.failed = lab, []

    def ok(self, condition: bool, what: str, hint: str = "") -> bool:
        print(("  ok    " if condition else "  MISS  ") + what + ("" if condition or not hint else f"\n          {hint}"))
        if not condition:
            self.failed.append(what)
        return condition

    def end(self) -> int:
        if self.failed:
            print(f"lab {self.lab}: {len(self.failed)} check(s) missing")
            return 1
        print(f"PASS: lab {self.lab}")
        return 0


# ------------------------------------------------------------------ start

EXTRAS = {
    "2.1": {
        "review-comments.md": """# Review of your pull request: the overdue rate

Two comments, one from each reviewer. Answer each with a commit on the same branch, then reply
under the comment with the commit id.

## Comment 1, from the analyst who built the report, on loans/metrics.py

BR05 had no returns at all in September (the branch was closed). overdue_rate divides by the
number of returns, so the September report would stop. Please return None for a month without
returns, and show "n/a" in the report.

Reply:

## Comment 2, from the head of branch services, on loans/report.py

Please call the column "Overdue rate" like the other rate, and say in the docstring what counts
as overdue: a return after the due date. A return on the due day is on time.

Reply:
""",
        "pull-request.md": """# Pull request: <title in the imperative>

## What changes

## Why

## How to check it

    <the command a reviewer runs, and what they should see>

## Answers to the review
""",
    },
    "2.4": {
        "findings.md": """# Findings: what leaks from this repository

One line per problem: where it is (file, and commit if it is only in history), what it is, and
the fix. Six problems are seeded.

| # | Where | What | Fix |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
""",
    },
    "3.4": {
        "issue-template.md": """# <one line: what failed>

**Step:** <the README step, by number and words>

**Command:**

    <exactly what you typed>

**What happened:**

    <the output, or its last lines>

**What the README says should happen:**

**Workaround, if you found one:** <what you did to go on; the README is still wrong>

**Machine:** <operating system, uv --version, git --version>
""",
    },
}


def start(lab: str, discard: bool) -> int:
    if lab not in states.LABS:
        raise SystemExit(f"no lab {lab}; the labs are {', '.join(states.LABS)}")
    if not CHECKPOINTS.exists():
        raise SystemExit("no checkpoints repository here: run labs/kit/setup.py first")
    folder = lab_dir(lab)
    if folder.exists():
        if not discard:
            raise SystemExit(f"{folder} exists and may hold your work. Pass --discard to replace it.")
        remove(folder)
    folder.mkdir(parents=True)
    tag = f"start/{lab}"
    kind, extra = states.HANDOUT[lab]
    if kind == "folder":
        name = "loan-logs" if lab == "1.2" else "loans-report"
        data = subprocess.run(["git", "archive", "--format=tar", tag], cwd=CHECKPOINTS, capture_output=True, check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(data)) as tar:
            tar.extractall(folder / name, filter="data")
        if lab == "1.1":
            os.chmod(folder / name / "output" / "report-2026-10.csv", 0o444)
        where = folder / name
    else:
        name = "visits-report" if lab == "3.4" else "loans-report"
        hub = folder / "hub" / f"{name}.git"
        hub.mkdir(parents=True)
        git(hub, "init", "-q", "--bare", "-b", "main")
        git(CHECKPOINTS, "push", "-q", str(hub), f"{tag}^{{commit}}:refs/heads/main")
        for hub_branch, branch in extra.items():
            git(CHECKPOINTS, "push", "-q", str(hub), f"{branch}:refs/heads/{hub_branch}")
        if kind == "hub-only":
            (folder / "workspace").mkdir()
            where = folder / "workspace"
        else:
            where = folder / name
            run(["git", "clone", "-q", "-c", "core.autocrlf=false", "-c", "core.longpaths=true", str(hub), str(where)], folder, check=True)
            git(where, "tag", tag)
    for file, text in EXTRAS.get(lab, {}).items():
        (folder / file).write_text(text, encoding="utf-8", newline="\n")
    if lab == "2.4":
        vault = folder / "vault"
        vault.mkdir()
        (vault / "keys.json").write_text(json.dumps({"keys": [{"key": KEY, "status": "active", "issued": "2026-08-03"}]}, indent=1) + "\n", encoding="utf-8")
        shutil.copyfile(HERE / "keyservice.py", folder / "keyservice.py")
    print(f"lab {lab} starts from {tag}: {where.relative_to(HERE).as_posix()}")
    print(f"next:  cd {where.relative_to(HERE).as_posix()}")
    return 0


# ------------------------------------------------------------------ reading the report

def report_table(project: Path, month: str = "2026-10", locked: bool = False) -> dict[str, dict[str, str]] | str:
    """Run the report in a project folder; its CSV as {branch: {column: value}}, or the error."""
    if locked:
        cmd = ["uv", "run", "--quiet", "python", "-m", "loans.report", "--month", month]
    else:
        cmd = ["uv", "run", "--quiet", "--no-project", "--with-requirements", "requirements.txt", "python", "-m", "loans.report", "--month", month]
    done = run(cmd, project)
    if done.returncode != 0:
        return (done.stderr or done.stdout).strip().splitlines()[-1] if (done.stderr or done.stdout).strip() else "failed"
    return read_csv(project / "output" / f"report-{month}.csv")


def read_csv(path: Path) -> dict[str, dict[str, str]]:
    with path.open(encoding="utf-8") as f:
        return {row["Branch"] if "Branch" in row else row["branch"]: row for row in csv.DictReader(f)}


def pct(n: int, d: int) -> str:
    return f"{n / d:.1%}"


def exported(repo: Path, ref: str) -> Path:
    """A temporary folder with the files of one commit."""
    out = Path(tempfile.mkdtemp(prefix="labcheck-"))
    data = subprocess.run(["git", "archive", "--format=tar", ref], cwd=repo, capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        tar.extractall(out, filter="data")
    return out


# ------------------------------------------------------------------ checks

def check_1_1(r: Report) -> None:
    p = lab_dir("1.1") / "loans-report"
    ini = (p / "config" / "settings.ini").read_text(encoding="utf-8")
    m = re.search(r"^\s*data_dir\s*=\s*(.+)$", ini, re.M)
    folder = m.group(1).strip() if m else ""
    r.ok(bool(folder) and not re.match(r"^([A-Za-z]:|/|\\)", folder), "settings.ini names the data folder relative to the project",
         f"data_dir is {folder!r}")
    out = p / "output" / "report-2026-10.csv"
    r.ok(not out.exists() or os.access(out, os.W_OK), "output/report-2026-10.csv can be written")
    oct_ = REF["report"]["2026-10"]
    for cwd, label in ((lab_dir("1.1"), "from the lab folder"), (p / "scripts", "from the scripts folder"), (p, "from the project folder")):
        done = run([bash(), str(p / "scripts" / "run_report.sh"), "2026-10"], cwd, env={k: v for k, v in clean_env().items() if k != "LOANS_DATA_DIR"})
        r.ok(done.returncode == 0, f"scripts/run_report.sh runs {label}", (done.stderr or done.stdout).strip()[-300:])
    if out.exists():
        table = read_csv(out)
        r.ok(table.get("BR01", {}).get("Loans") == str(oct_["BR01"]["loans"]), f"the report counts {oct_['BR01']['loans']} October loans at BR01")


def check_1_2(r: Report) -> None:
    p = lab_dir("1.2") / "loan-logs"
    script = p / "counts.sh"
    if not r.ok(script.exists(), "counts.sh exists in loan-logs"):
        return
    done = run([bash(), "counts.sh"], p)
    r.ok(done.returncode == 0, "bash counts.sh exits with 0", done.stderr.strip()[-200:])
    lines = {" ".join(l.split()) for l in done.stdout.splitlines()}
    q = REF["pipelines"]
    r.ok(str(q["q1_october_loans"]) in lines, f"question 1: a line that says {q['q1_october_loans']}")
    r.ok(all(f"{n} {m}" in lines for m, n in q["q2_loans_per_month"].items()), "question 2: loans per month, three lines")
    hits = sum(f"{n} {k}" in lines for k, n in q["q3_loans_per_branch_month"].items())
    r.ok(hits == len(q["q3_loans_per_branch_month"]), f"question 3: {hits} of {len(q['q3_loans_per_branch_month'])} branch-month counts",
         "lower-case br04 lines must count as BR04; headers and comments are not loans")
    b = q["q4_busiest"]
    r.ok(f"{b['loans']} {b['key']}" in lines, "question 4: the busiest branch-month, on one line")
    r.ok(str(q["q5_malformed_lines"]) in lines, f"question 5: a line that says {q['q5_malformed_lines']}")


def check_1_3(r: Report) -> None:
    p = lab_dir("1.3") / "loans-report"
    if not r.ok((p / ".git").exists(), "loans-report is a git repository"):
        return
    count = int(git(p, "rev-list", "--count", "HEAD", check=False) or 0)
    r.ok(count >= 5, f"at least five commits ({count})")
    tracked = git(p, "ls-files").splitlines()
    r.ok((p / ".gitignore").exists() and ".gitignore" in tracked, ".gitignore exists and is committed")
    for bad in ("output/", "exports/", "__pycache__/"):
        r.ok(not any(t.startswith(bad) or f"/{bad}" in t for t in tracked), f"nothing under {bad} is tracked")
    r.ok(not any(t == ".env" or t.endswith("/.env") for t in tracked), ".env is not tracked")
    history = git(p, "log", "--all", "-p", check=False)
    r.ok(KEY not in history, "the catalogue key is in no commit")
    env = p / ".env"
    r.ok(env.exists() and KEY in env.read_text(encoding="utf-8"), "the key is kept in .env, which is ignored")


def check_1_4(r: Report) -> None:
    p = lab_dir("1.4") / "loans-report"
    text = (p / "loans" / "metrics.py").read_text(encoding="utf-8")
    r.ok("def loans_per_member" in text, "loans_per_member is back in loans/metrics.py")
    r.ok('"""Renewals per loan."""' in text, "the docstrings of the tidy commit are kept")
    subjects = git(p, "log", "--format=%s").splitlines()
    r.ok(any(s.startswith('Revert "Simplify the renewal rate"') for s in subjects), "a revert commit undoes the renewal rate change")
    r.ok(run(["git", "merge-base", "--is-ancestor", "start/1.4", "HEAD"], p).returncode == 0, "every commit of start/1.4 is still in the history")
    table = report_table(p)
    if r.ok(isinstance(table, dict), "the October report runs", str(table)):
        o = REF["report"]["2026-10"]["BR01"]
        r.ok(table["BR01"].get("Renewal rate") == pct(o["renewals"], o["loans"]), f"BR01 renewal rate is {pct(o['renewals'], o['loans'])}")
        r.ok("Loans per member" in table["BR01"], "the Loans per member column is back")


def check_2_1(r: Report) -> None:
    folder = lab_dir("2.1")
    hub = folder / "hub" / "loans-report.git"
    branches = [b for b in git(hub, "for-each-ref", "--format=%(refname:short)", "refs/heads").split() if b != "main"]
    branch = next((b for b in branches if "def overdue_rate" in git(hub, "show", f"{b}:loans/metrics.py", check=False)), None)
    if not r.ok(branch is not None, "a branch on the hub adds overdue_rate", "push your branch: git push -u origin <branch>"):
        return
    ahead = int(git(hub, "rev-list", "--count", f"main..{branch}"))
    r.ok(ahead >= 3, f"{branch} has the change and two answers as commits ({ahead} commits)")
    tmp = exported(hub, branch)
    try:
        probe = run(["uv", "run", "--quiet", "--no-project", "python", "-c",
                     "from loans import metrics; print(metrics.overdue_rate([], 'BR05'), metrics.percent(None))"], tmp)
        r.ok(probe.stdout.split() == ["None", "n/a"], "no returns gives None, shown as n/a (comment 1)", probe.stdout + probe.stderr[-200:])
        doc = (tmp / "loans" / "metrics.py").read_text(encoding="utf-8")
        r.ok(re.search(r"due (date|day)", doc.split("def overdue_rate")[1].split("def ")[0]) is not None, "the docstring says what counts as overdue (comment 2)")
        table = report_table(tmp)
        if r.ok(isinstance(table, dict), "the October report runs on the branch", str(table)):
            o = REF["report"]["2026-10"]["BR01"]
            r.ok(table["BR01"].get("Overdue rate") == pct(o["overdue"], o["returns"]), f"BR01 overdue rate is {pct(o['overdue'], o['returns'])}, in a column named Overdue rate")
    finally:
        remove(tmp)
    pr = folder / "pull-request.md"
    words = len(re.sub(r"<[^>]*>|#", "", pr.read_text(encoding="utf-8")).split()) if pr.exists() else 0
    r.ok(words >= 40, f"pull-request.md is filled in ({words} words)")


def check_2_2(r: Report) -> None:
    hub = lab_dir("2.2") / "hub" / "loans-report.git"
    for b in ("feature/members-column", "feature/returns-column"):
        r.ok(run(["git", "merge-base", "--is-ancestor", b, "main"], hub).returncode == 0, f"{b} is merged into main on the hub")
    tmp = exported(hub, "main")
    try:
        files = "".join(f.read_text(encoding="utf-8") for f in tmp.rglob("*.py"))
        r.ok("<<<<<<<" not in files and ">>>>>>>" not in files, "no conflict markers are left")
        r.ok("def active_members" in files and "def returns" in files, "both new functions are in metrics.py")
        table = report_table(tmp)
        if r.ok(isinstance(table, dict), "the October report runs on main", str(table)):
            o = REF["report"]["2026-10"]["BR01"]
            r.ok(table["BR01"].get("Members") == str(o["members"]), f"BR01 Members is {o['members']}")
            r.ok(table["BR01"].get("Returns") == str(o["returns"]), f"BR01 Returns is {o['returns']}")
    finally:
        remove(tmp)
    merges = int(git(hub, "rev-list", "--count", "--merges", "main", check=False) or 0)
    r.ok(merges >= 2, f"the history shows the merges ({merges} merge commits on main)")


def check_2_3(r: Report) -> None:
    folder = lab_dir("2.3")
    p = folder / "loans-report"
    tracked = git(p, "ls-files").splitlines()
    for f in ("pyproject.toml", "uv.lock", ".python-version"):
        r.ok(f in tracked, f"{f} is committed")
    if "pyproject.toml" in tracked:
        r.ok("tabulate" in (p / "pyproject.toml").read_text(encoding="utf-8"), "pyproject.toml declares tabulate")
    lock = run(["uv", "lock", "--locked"], p)
    r.ok(lock.returncode == 0, "uv.lock matches pyproject.toml", lock.stderr.strip()[-200:])
    fresh = folder / "fresh"
    if r.ok((fresh / ".git").exists(), "a fresh clone exists in 2.3/fresh"):
        r.ok(git(fresh, "rev-parse", "HEAD") == git(p, "rev-parse", "HEAD"), "the fresh clone is at your last commit")
        a, b = p / "output" / "report-2026-10.csv", fresh / "output" / "report-2026-10.csv"
        r.ok(a.exists() and b.exists() and a.read_bytes() == b.read_bytes(), "the October report is byte for byte the same in both folders")
    log = folder / "install.log"
    r.ok(log.exists() and log.stat().st_size > 0, "install.log holds the fresh install's output")


def check_2_4(r: Report) -> None:
    folder = lab_dir("2.4")
    p = folder / "loans-report"
    r.ok(git(p, "rev-list", "--all", "--", "config/settings.ini") == "", "config/settings.ini is in no commit")
    r.ok(git(p, "rev-list", "--all", "--", "exports/borrowers_2026-10.csv") == "", "the borrower export is in no commit")
    r.ok(KEY not in git(p, "log", "--all", "-p", check=False), "the old key appears nowhere in the history")
    state = json.loads((folder / "vault" / "keys.json").read_text(encoding="utf-8"))
    old = [k for k in state["keys"] if k["key"] == KEY]
    r.ok(bool(old) and old[0]["status"] == "revoked", "the leaked key is revoked")
    r.ok(any(k["status"] == "active" for k in state["keys"] if k["key"] != KEY), "a new key is issued, in the vault")
    hooks = git(p, "config", "--get", "core.hooksPath", check=False)
    hook = (p / hooks / "pre-commit") if hooks else (p / ".git" / "hooks" / "pre-commit")
    if r.ok(hook.exists(), f"a pre-commit hook exists ({hook.relative_to(p).as_posix()})"):
        tmp = Path(tempfile.mkdtemp(prefix="hook-"))
        try:
            clone = tmp / "c"
            run(["git", "clone", "-q", str(p), str(clone)], tmp, check=True)
            if hooks:
                git(clone, "config", "core.hooksPath", hooks)
                if not (clone / hooks / "pre-commit").exists():
                    (clone / hooks).mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(hook, clone / hooks / "pre-commit")
            else:
                shutil.copyfile(hook, clone / ".git" / "hooks" / "pre-commit")
            git(clone, "config", "user.name", "Check")
            git(clone, "config", "user.email", "check@sanabel.example")
            (clone / "leak.ini").write_text("api_key = SNBL-AAAAbbbbCCCCdddd1234\n", encoding="utf-8")
            git(clone, "add", "leak.ini")
            blocked = run(["git", "commit", "-q", "-m", "try a key"], clone).returncode != 0
            r.ok(blocked, "the hook blocks a commit that adds a key")
        finally:
            remove(tmp)
    found = folder / "findings.md"
    text = found.read_text(encoding="utf-8").lower() if found.exists() else ""
    marks = [("settings.ini", "key"), ("borrowers",), ("loans_all_months",), ("run-2026-10.log", "run log"), (".env", "smtp"), ("run_report.sh", "d:/")]
    hits = sum(any(m in text for m in group) for group in marks)
    r.ok(hits >= 5, f"findings.md names at least five of the six problems ({hits})")
    hub = folder / "hub" / "loans-report.git"
    if KEY in git(hub, "log", "--all", "-p", check=False):
        print("  note  the hub still holds the old history: force-push the cleaned branch (lab page, step 4)")


def check_3_1(r: Report) -> None:
    p = lab_dir("3.1") / "loans-report"
    tests = p / "tests" / "test_metrics.py"
    text = tests.read_text(encoding="utf-8") if tests.exists() else ""
    n = len(re.findall(r"^def test_", text, re.M))
    r.ok(n >= 5, f"at least five test functions ({n})")
    done = run(["uv", "run", "--quiet", "pytest", "-q"], p)
    r.ok(done.returncode == 0, "uv run pytest passes", done.stdout.strip()[-300:])
    tmp = exported(p, "HEAD")
    try:
        (tmp / "tests" / "test_metrics.py").write_text(text, encoding="utf-8")
        (tmp / "loans" / "metrics.py").write_text(git(p, "show", "start/3.1:loans/metrics.py") + "\n", encoding="utf-8")
        before = run(["uv", "run", "--quiet", "pytest", "-q"], tmp)
        r.ok(before.returncode == 1, "your tests fail on the code as it was at start/3.1 (they catch the empty month)")
    finally:
        remove(tmp)
    sept = report_table(p, "2026-09", locked=True)
    if r.ok(isinstance(sept, dict), "the September report runs", str(sept)):
        r.ok(sept["BR05"].get("Renewal rate") == "n/a", "BR05 in September shows n/a")


def check_3_2(r: Report) -> None:
    p = lab_dir("3.2") / "loans-report"
    flows = sorted((p / ".github" / "workflows").glob("*.y*ml")) + sorted((p / ".forgejo" / "workflows").glob("*.y*ml"))
    if not r.ok(bool(flows), "a workflow file in .github/workflows or .forgejo/workflows"):
        return
    text = flows[0].read_text(encoding="utf-8")
    r.ok("uv sync --locked" in text, "it installs from the lock file (uv sync --locked)")
    r.ok("pytest" in text, "it runs the tests")
    r.ok(flows[0].relative_to(p).as_posix() in git(p, "ls-files", "main").splitlines() or flows[0].relative_to(p).as_posix() in git(p, "ls-tree", "-r", "--name-only", "main").splitlines(), "the workflow is committed on main")
    green = run(["uv", "run", "--quiet", "tools/ci_local.py", "--ref", "main"], p)
    r.ok(green.returncode == 0, "the local run on main passes", green.stdout.strip()[-300:])
    red = run(["uv", "run", "--quiet", "tools/ci_local.py", "--ref", "seeded/overdue-boundary"], p)
    r.ok(red.returncode == 1 and "FAIL" in red.stdout, "the local run on seeded/overdue-boundary fails at the tests",
         "merge main into the seeded branch first: the pipeline lives on the branch")
    r.ok("ahead" not in git(p, "status", "-sb").splitlines()[0], "main is pushed to the hub")


def check_3_3(r: Report) -> None:
    p = lab_dir("3.3") / "loans-report"
    readme = (p / "README.md").read_text(encoding="utf-8")
    r.ok("git clone" in readme and "uv sync --locked" in readme, "the README starts from a clean clone and a locked install")
    done = run(["uv", "run", "--quiet", "tools/check_readme.py"], p)
    r.ok(done.returncode == 0, "the results table is what its command prints", done.stdout.strip()[-300:])
    log = p / "CHANGELOG.md"
    r.ok(log.exists() and "1.0.0" in log.read_text(encoding="utf-8"), "CHANGELOG.md has an entry for 1.0.0")
    r.ok(git(p, "cat-file", "-t", "v1.0.0", check=False) == "tag", "an annotated tag v1.0.0")
    r.ok(git(p, "status", "--porcelain") == "", "everything is committed")


def check_3_4(r: Report) -> None:
    folder = lab_dir("3.4")
    r.ok((folder / "workspace" / "visits-report" / ".git").exists(), "the project was cloned into 3.4/workspace")
    issues = sorted((folder / "issues").glob("*.md")) if (folder / "issues").exists() else []
    r.ok(len(issues) >= 3, f"at least three issues in 3.4/issues ({len(issues)})")
    text = "\n".join(i.read_text(encoding="utf-8") for i in issues).lower()
    r.ok(any(w in text for w in ("uv.lock", "--locked", "lockfile", "lock file")), "an issue for the install step (the lock file)")
    r.ok(any(w in text for w in ("visits/report.py", "modulenotfounderror", "no module named")), "an issue for the run command")
    r.ok("br03" in text, "an issue for the published result that does not match (BR03)")
    r.ok(all("command" in i.read_text(encoding="utf-8").lower() for i in issues), "every issue gives the command")


CHECKS = {k.replace("check_", "").replace("_", "."): v for k, v in globals().items() if k.startswith("check_")}


def main() -> int:
    parser = argparse.ArgumentParser(description="Start or check a lab")
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("start")
    s.add_argument("lab")
    s.add_argument("--discard", action="store_true")
    c = sub.add_parser("check")
    c.add_argument("lab")
    sub.add_parser("list")
    args = parser.parse_args()
    if args.command == "start":
        return start(args.lab, args.discard)
    if args.command == "list":
        for lab in states.LABS:
            print(f"{lab}  {'started' if lab_dir(lab).exists() else '-'}")
        return 0
    if args.lab not in CHECKS:
        raise SystemExit(f"no lab {args.lab}")
    if not lab_dir(args.lab).exists():
        raise SystemExit(f"lab {args.lab} is not started: uv run lab.py start {args.lab}")
    print(f"checking lab {args.lab}")
    r = Report(args.lab)
    CHECKS[args.lab](r)
    return r.end()


if __name__ == "__main__":
    sys.exit(main())

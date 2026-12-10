"""Every lab's starting state, as branches of commits in the checkpoints repository.

A branch is (parent, commits). The parent is another branch, "orphan:project" (a history that
starts from the folder labs/kit/project) or "orphan:visits" (the lab 3.4 project). A commit is
(author, message, operations), or ("merge", author, branch, message, operations) for a merge
whose conflicts the operations resolve, or ("revert", author, text) to revert the last commit
whose subject contains the text.

Operations:
    ("code", "metrics", version)       loans/metrics.py from sources.metrics(version)
    ("code", "report", columns, md)    loans/report.py from sources.report(columns, md)
    ("file", path, kit_file)           a file copied from labs/kit/files/ (or another kit folder)
    ("text", path, text)               a file with this text
    ("tree", kit_folder)               every file of a kit folder
    ("rm", path)                       remove a file or folder
    ("big", path)                      a deterministic output file of about 2 MB (lab 2.4)

LABS maps each lab to its branch; the tag start/<lab> is put on the branch's last commit.
"""

from __future__ import annotations

# The case people are roles: each commit author is a role with a role mailbox.
ANALYST = "Report Analyst"
SYSADMIN = "Systems Administrator"
MEMBERSHIP = "Membership Officer"
CIRCULATION = "Circulation Officer"
MAILS = {ANALYST: "analyst@sanabel.example", SYSADMIN: "sysadmin@sanabel.example",
         MEMBERSHIP: "membership@sanabel.example", CIRCULATION: "circulation@sanabel.example"}

FRAGILE = [("tree", "project"), ("code", "metrics", "m1"), ("code", "report", "m1", False)]

FIXED_1_1 = [
    ("file", "config/settings.ini", "files/settings_with_key.ini"),
    ("file", "scripts/run_report.sh", "files/run_report.sh"),
]

DAY1 = [
    (ANALYST, "Add the monthly loans report", [
        ("tree", "project"), ("rm", "output"), ("rm", "exports"), ("rm", "data/raw"),
        ("code", "metrics", "m1"), ("code", "report", "m1", False),
        ("file", "config/settings.ini", "files/settings.ini"), ("file", "scripts/run_report.sh", "files/run_report.sh"),
        ("rm", "README.md")]),
    (ANALYST, "Ignore outputs, exports, caches and the .env file", [("file", ".gitignore", "files/gitignore")]),
    (ANALYST, "Read the catalogue key from the environment", [("file", ".env.example", "files/env.example")]),
    (ANALYST, "Add three months of synthetic loan logs", [("tree", "project/data/raw:data/raw")]),
    (ANALYST, "Add a README with the run command", [("file", "README.md", "files/README_day1.md")]),
]

AFTER_DAY1 = [
    (SYSADMIN, "Say where the monthly logs come from", [("file", "README.md", "files/README_day1_logs.md")]),
    (ANALYST, "Tidy the metrics module", [("code", "metrics", "tidy"), ("code", "report", "tidy", False)]),
    (MEMBERSHIP, "Add a Markdown format to the report", [("code", "metrics", "tidy"), ("code", "report", "tidy", True)]),
    (ANALYST, "Simplify the renewal rate", [("code", "metrics", "bad")]),
    (SYSADMIN, "Note the monthly schedule in the README", [("file", "README.md", "files/README_day1_schedule.md")]),
]

FIX_1_4 = [
    (ANALYST, "Restore loans_per_member and its report column", [("code", "metrics", "restored"), ("code", "report", "m1", True)]),
    ("revert", ANALYST, "Simplify the renewal rate"),
]

PR_2_1 = [
    (ANALYST, "Add the overdue rate to the report", [("code", "metrics", "overdue1"), ("code", "report", "overdue1", True)]),
    (ANALYST, "Show n/a when a branch had no returns", [("code", "metrics", "overdue2")]),
    (ANALYST, "Name the column Overdue rate and say what counts as overdue", [("code", "metrics", "overdue"), ("code", "report", "overdue", True)]),
]

BRANCHES: dict[str, tuple[str, list]] = {
    # Day 1
    "lab/1.1": ("orphan:project", [(ANALYST, "The loans report as found on the shared drive", FRAGILE)]),
    "lab/1.2": ("orphan:project", [(ANALYST, "Three months of branch loan logs", [("tree", "project/data/raw:data/raw")])]),
    "lab/1.3": ("lab/1.1", [(ANALYST, "The loans report after lab 1.1", FIXED_1_1)]),
    "lab/1.4": ("orphan:project", DAY1 + AFTER_DAY1),
    # Day 2
    "lab/2.1": ("lab/1.4", FIX_1_4),
    "ref/2.1": ("lab/2.1", PR_2_1),
    "lab/2.2": ("lab/2.1", [("merge", ANALYST, "ref/2.1", "Merge pull request 1: the overdue rate", [])]),
    "feature/members-column": ("lab/2.2", [(MEMBERSHIP, "Add the members column", [("code", "metrics", "members"), ("code", "report", "members", True)])]),
    "feature/returns-column": ("lab/2.2", [(CIRCULATION, "Add the returns column", [("code", "metrics", "returns"), ("code", "report", "returns", True)])]),
    "lab/2.3": ("lab/2.2", [
        ("merge", ANALYST, "feature/members-column", "Merge pull request 2: the members column", []),
        ("merge", ANALYST, "feature/returns-column", "Merge pull request 3: the returns column, beside members",
         [("code", "metrics", "merged"), ("code", "report", "merged", True)]),
        (SYSADMIN, "Describe the report's columns in the README", [("file", "README.md", "files/README_day1_columns.md")]),
    ]),
    "lab/2.4": ("orphan:project", [
        (ANALYST, "First version of the loans report", FRAGILE + [("rm", "output"), ("rm", "exports")]),
        (ANALYST, "Add the borrower export for the overdue letters", [("tree", "project/exports:exports")]),
        (ANALYST, "Keep the full output of every month", [("big", "output/loans_all_months.csv")]),
        (ANALYST, "Keep the run log", [("file", "logs/run-2026-10.log", "files/run-2026-10.log")]),
        (ANALYST, "Add the mailer settings", [("file", ".env", "files/leaky.env")]),
        (ANALYST, "Remove the settings file from the repository", [
            ("rm", "config/settings.ini"), ("file", "config/settings.example.ini", "files/settings.example.ini"),
            ("file", "scripts/run_report.sh", "files/run_report_drive.sh")]),
        (ANALYST, "Delete the borrower export", [("rm", "exports")]),
        (SYSADMIN, "Add the course secret scanner", [("file", "tools/scan_secrets.py", "tools/scan_secrets.py")]),
    ]),
    # Day 3
    "lab/3.1": ("lab/2.3", [
        (ANALYST, "Declare the dependencies and lock them with uv", [
            ("rm", "requirements.txt"), ("file", "pyproject.toml", "files/pyproject.toml"), ("file", "uv.lock", "files/uv.lock"),
            ("file", ".python-version", "files/python-version"), ("file", "scripts/run_report.sh", "files/run_report_locked.sh"),
            ("file", "README.md", "files/README_day2.md")]),
        (ANALYST, "Add an empty test module", [("file", "tests/test_metrics.py", "files/test_metrics_empty.py")]),
    ]),
    "lab/3.2": ("lab/3.1", [
        (ANALYST, "Test the rate functions", [("file", "tests/test_metrics.py", "files/test_metrics.py")]),
        (ANALYST, "Give no rate for a month without loans", [("code", "metrics", "safe")]),
        (SYSADMIN, "Add the local CI runner", [("file", "tools/ci_local.py", "tools/ci_local.py")]),
    ]),
    "seeded/overdue-boundary": ("lab/3.2", [(MEMBERSHIP, "Count a return on the due day as overdue", [("code", "metrics", "seeded")])]),
    "lab/3.3": ("lab/3.2", [
        (ANALYST, "Run the tests on every push", [("file", ".github/workflows/tests.yml", "files/tests.yml")]),
        (SYSADMIN, "Add the README checker", [("file", "tools/check_readme.py", "tools/check_readme.py")]),
    ]),
    "ref/3.3": ("lab/3.3", [
        (ANALYST, "Write the rebuild steps and the October results", [("file", "README.md", "files/README_v1.md")]),
        (ANALYST, "Start the change log at 1.0.0", [("file", "CHANGELOG.md", "files/CHANGELOG.md")]),
    ]),
    "lab/3.4": ("orphan:visits", [
        (SYSADMIN, "Visits report 0.3", [("tree", "visits"), ("rm", "uv.lock"), ("rm", "pyproject.toml"),
                                     ("rm", "python-version"), ("rm", "gitignore"),
                                     ("file", ".gitignore", "visits/gitignore"), ("file", ".python-version", "visits/python-version"),
                                     ("file", "pyproject.toml", "files/visits_pyproject_old.toml"), ("file", "uv.lock", "visits/uv.lock")]),
        (SYSADMIN, "Parse dates with dateutil", [("file", "pyproject.toml", "visits/pyproject.toml")]),
    ]),
}

TAGS = {"ref/3.3": ("v1.0.0", "Loans report 1.0.0")}

LABS = {
    "1.1": "lab/1.1", "1.2": "lab/1.2", "1.3": "lab/1.3", "1.4": "lab/1.4",
    "2.1": "lab/2.1", "2.2": "lab/2.2", "2.3": "lab/2.3", "2.4": "lab/2.4",
    "3.1": "lab/3.1", "3.2": "lab/3.2", "3.3": "lab/3.3", "3.4": "lab/3.4",
}

# How each lab is handed out: "folder" (the files only, no history), "repo" (a clone of a hub),
# with the extra branches the hub carries, as {name on the hub: branch of the checkpoints}.
HANDOUT = {
    "1.1": ("folder", {}), "1.2": ("folder", {}), "1.3": ("folder", {}),
    "1.4": ("repo", {}), "2.1": ("repo", {}),
    "2.2": ("repo", {"feature/members-column": "feature/members-column", "feature/returns-column": "feature/returns-column"}),
    "2.3": ("repo", {}), "2.4": ("repo", {}), "3.1": ("repo", {}),
    "3.2": ("repo", {"seeded/overdue-boundary": "seeded/overdue-boundary"}),
    "3.3": ("repo", {}), "3.4": ("hub-only", {}),
}

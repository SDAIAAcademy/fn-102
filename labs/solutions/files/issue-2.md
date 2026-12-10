# The run command of step 4 fails: No module named 'visits'

**Step:** 4, "Produce the October table"

**Command:**

    uv run python visits/report.py --month 2026-10

**What happened:**

    ModuleNotFoundError: No module named 'visits'

**What the README says should happen:** the table prints.

**Workaround, if you found one:** `uv run python -m visits.report --month 2026-10` works: run as a module, the project folder is on the import path.

**Machine:** see the lab log

# uv sync --locked fails: the lock file is out of date

**Step:** 2, "Install exactly what the lock file says"

**Command:**

    uv sync --locked

**What happened:**

    error: The lockfile at `uv.lock` needs to be updated, but `--locked` was provided.

**What the README says should happen:** the packages install from the lock file.

**Workaround, if you found one:** `uv lock` then `uv sync`, but then I install versions nobody tested. The last commit added python-dateutil to pyproject.toml without running `uv lock`.

**Machine:** see the lab log

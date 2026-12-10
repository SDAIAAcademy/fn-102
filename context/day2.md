---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.1.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/slides/day2.html"
---

# Command Line, Git and Reproducible Projects

## Day 2: Collaborate and lock

Branches, reviews, conflicts, a locked environment and a clean history

#### [day2#title] Collaborate and lock

*SDAIA Academy · Command Line, Git and Reproducible Projects*

Day 2: Branches, reviews, conflicts, a locked environment and a clean history

Data & AI Foundations Track · 3 teaching days + capstone day · 4 sessions · 4 labs · FN-102

#### [day2#agenda] Collaborate and lock

*Today*

- **Session 1 · Branches and pull requests**: Branches as pointers, remotes, pushing over SSH, and pull requests with a review that is answered
- **Session 2 · Merge conflicts**: How a three-way merge decides, what conflict markers mean, and resolving so that both sides' work survives
- **Session 3 · Environments and lock files**: Virtual environments, declared dependencies, lock files and a pinned interpreter, so that a clean machine installs the same thing
- **Session 4 · Secrets and large files**: Where keys, personal data, large outputs and machine paths leak into a project, and the order of the fix: rotate, then clean, then block

#### [day2#review-day1] Which undo fits this mistake?

*Review of Day 1*

**Question:** The analyst edited `loans/report.py` and ran `git add` on it, but has not committed. He wants the staged change out of the next commit and the edit kept in his file. What does he run?

- A. git revert HEAD
- B. git restore --staged loans/report.py
- C. git restore loans/report.py
- D. git reset --hard

### Session 1: Branches and pull requests

#### [day2#s1] Branches and pull requests

*Session 1*

- Create a branch, commit on it and push it to a remote
- Write a pull request description a reviewer can act on
- Answer review comments with new commits, not new branches

#### [day2#branch-is-a-pointer] A branch is a movable name for one commit, not a copy of the files

*What a branch is*

1. **8cac2a0** Revert "Simplify the renewal rate"
2. **33526f2** Add the overdue rate
3. **1426e5b** Show n/a when no returns

- **main.** Still points at `8cac2a0`.
- **feature/overdue-rate.** Moves forward with each commit you make on it.
- **HEAD.** The branch you are on: where the next commit goes.

#### [day2#switch-and-commit] Create the branch first, then commit; main stays as it was

*Working on a branch*

```bash
# file: terminal
git switch -c feature/overdue-rate    # create and move onto it
# edit loans/metrics.py and loans/report.py
git commit -am "Add the overdue rate to the report"
git switch main                        # the files go back to main's version
git switch feature/overdue-rate        # and forward again
git branch -v                          # every branch and its last commit
```

> **Uncommitted work travels.** Switching with edits not committed carries them along, or refuses if they would be overwritten. Commit first.

#### [day2#remotes-push-pull] A remote is another copy of the repository; push and fetch move commits between them

*Sharing commits*

| Command | Moves |
| --- | --- |
| `git clone <address>` | a whole copy, with `origin` pointing back to it |
| `git push -u origin feature/overdue-rate` | your branch's new commits to the remote |
| `git fetch origin` | the remote's new commits, without touching your files |
| `git pull` | fetch, then merge into your branch |

In the labs, `hub/loans-report.git` stands for the class Git host: a bare repository with no working files, which is all a host stores.

#### [day2#ssh-remote-address] A remote address over SSH uses your key; over HTTPS, a token

*How your laptop proves who you are*

```bash
# file: terminal
git remote -v
git remote set-url origin git@git.sanabel.example:loans/loans-report.git
ssh -T git@git.sanabel.example
```

- **SSH.** The public key you added on Day 1. Nothing to type on each push.
- **HTTPS.** An access token from the host, kept by Git's credential helper, never in a file of the project.

#### [day2#pull-request-is-a-request] A pull request asks to merge a branch, and keeps the conversation about it

*What a pull request records*

- **The branch.** Its commits; new pushes update the request.
- **The description.** What, why, how to check it.
- **The review.** Comments on lines, answers, approval.
- **The checks.** The pipeline's result (Day 3).

> **Not a Git object.** The host keeps the pull request; Git keeps the branch and, after the merge, a merge commit that names it.

#### [day2#pull-request-description] Say what changes, why, and the command that shows it works

*A description a reviewer can act on*

```markdown
<!-- file: pull-request.md -->
## What changes
overdue_rate in loans/metrics.py and an "Overdue rate" column.

## Why
The branch heads want to see whether reminder letters work.

## How to check it
    uv run --with-requirements requirements.txt python -m loans.report --month 2026-10
BR01 shows 19.5% (31 of 159 returns late).
```

#### [day2#review-etiquette] Comment on the code with a reason; answer with a commit

*Reviewing and being reviewed*

- **As the reviewer.** Point at a line. Say what happens and why it matters: "BR05 had no returns in September; this divides by zero." Ask, or suggest a fix. Approve when your comments are answered.
- **As the author.** One commit per comment, on the same branch, pushed. Reply with the commit id. Disagree with a reason, not silence.

> **Readable history.** The answers are commits a later reader can find with `git log`, not edits that vanish.

#### [day2#overdue-rate-measured] BR05's overdue rate shows why comment 1 mattered

*October 2026, from the lab run*

| Item | Value |
| --- | --- |
| BR01 | 19.5% |
| BR03 | 23.2% |
| BR04 | 25.6% |
| BR05 | 52.1% |
| BR06 | 17.0% |

BR05 was closed in September: no returns at all that month, then 38 of 73 October returns late. Without comment 1, September's report stops on a division by zero.

#### [day2#checkpoint-1] Two reviewers left comments on your pull request

*Checkpoint*

**Question:** Your pull request from `feature/overdue-rate` has two review comments. What is the best way to answer them?

- A. Open a new branch and a new pull request with the fixes
- B. Fix it on main and close the pull request
- C. Commit each fix on feature/overdue-rate and push; reply with the commit ids
- D. Reply to each comment explaining the fix you intend

#### [day2#lab-2-1] A pull request for the overdue rate

Lab 2.1 · 25 min

Open a pull request that adds an overdue-rate metric to the report and answer two review comments with commits on the same branch.

[D2_1_pull_request.html](https://sdaiaacademy.github.io/fn-102/labs/D2_1_pull_request.html)

- [ ] Branch from main and add overdue_rate (7 min)
- [ ] Add the column to the report and run it (4 min)
- [ ] Push the branch and write the pull request description (5 min)
- [ ] Answer the two review comments with commits (7 min)
- [ ] Check the branch on the hub (2 min)
- [ ] ✱ Stretch: Create an SSH key, add it to the class host and push over SSH

### Session 2: Merge conflicts

#### [day2#s2] Merge conflicts

*Session 2*

- Explain how a three-way merge uses the common ancestor
- Read conflict markers and resolve them by hand
- Verify after a merge that both changes still work

#### [day2#two-colleagues-same-lines] Two colleagues each added a column, in the same lines, from the same commit

*The situation of Lab 2.2*

```bash
# file: git log --oneline --graph --all
* 96b02e6 (origin/feature/returns-column) Add the returns column
| * 3494e26 (origin/feature/members-column) Add the members column
|/
*   2ee4598 (main) Merge pull request 1: the overdue rate
```

- **Membership officer.** "Members": members who borrowed that month.
- **Circulation officer.** "Returns": items that came back.

#### [day2#three-way-merge] A merge compares both sides with their common ancestor

*How Git merges*

1. **Base** 2ee4598, where both started
2. **Ours** main, now with the Members column
3. **Theirs** the returns branch

| A line changed on | Git does |
| --- | --- |
| one side only | takes that side |
| both sides, the same way | takes it once |
| both sides, differently | stops: a conflict for a person to decide |

#### [day2#fast-forward-or-merge-commit] With nothing new on main, a merge can just move the name forward

*Two ways a merge can end*

- **Fast-forward.** `main` moves to the members commit. No merge commit; the graph is a line. You cannot see later that it was a pull request.
- **A merge commit (`--no-ff`).** A commit with two parents, "Merge pull request 2: the members column". The pull request stays visible in the history.

> **In the labs.** Use `--no-ff`: the check reads the merge commits. Hosts offer both, plus "squash".

#### [day2#conflict-markers] Conflict markers show both versions of the lines; neither is wrong

*The real conflict in loans/report.py*

```python
# file: loans/report.py
<<<<<<< HEAD
HEADER = ["Branch", "Loans", "Renewal rate", "Loans per member", "Overdue rate", "Members"]
=======
HEADER = ["Branch", "Loans", "Renewal rate", "Loans per member", "Overdue rate", "Returns"]
>>>>>>> origin/feature/returns-column
```

- **Above =======.** HEAD: main, with the Members column.
- **Below =======.** The branch you are merging: the returns branch.
- **The answer.** One line with both: "Members", "Returns".

#### [day2#resolve-steps] Edit, remove the markers, run it, then commit the merge

*Resolving, step by step*

1. **1 · Read** `git status`, `git diff`
2. **2 · Edit** keep both intents, one version
3. **3 · Verify** no markers left; the report runs
4. **4 · Commit** `git add`, `git commit`

> **Way out.** `git merge --abort` puts everything back as it was before the merge.

#### [day2#ours-theirs-loses-work] Taking one side for the whole file silently deletes the other person's work

*What goes wrong*

```bash
# file: terminal
git checkout --theirs loans/report.py   # the returns branch's file, whole
git add loans/report.py
git commit                              # the Members column is gone, and no error says so
```

> **The test of a resolution.** Both colleagues' changes still work after the merge. LO4's evidence is exactly that: integrated, with neither side's work lost.

#### [day2#merge-or-rebase] Rebase replays your commits on top of main; never rebase what others have pulled

*The other way to integrate*

- **git rebase main.** Your branch's commits are copied onto the newest main, with new ids. A straight line, and conflicts one commit at a time.
- **The rule.** Rebase your own branch before you share it. Once others have it, new ids mean their copies disagree with yours.

#### [day2#fewer-conflicts] Small, short-lived branches meet fewer conflicts

*Prevention*

- **Merge often:** a branch that lives a day meets a day of others' changes
- **One change per pull request:** a column, not a column and a refactoring
- **Pull before you start:** `git switch main`, `git pull`, then branch
- **Talk:** two people editing `HEADER` the same morning is a conversation, not a merge

#### [day2#checkpoint-2] The quickest way out of the conflict

*Checkpoint*

**Question:** Merging the returns branch conflicts in `loans/report.py`. The analyst runs `git checkout --theirs loans/report.py`, then `git add` and `git commit`. The report runs. What happened?

- A. Both columns are in the report
- B. The Returns column was dropped
- C. Git refused the commit because of the conflict
- D. The Members column was silently dropped from report.py

#### [day2#lab-2-2] Both changes survive

Lab 2.2 · 25 min

In teams of three, resolve a seeded conflict between two colleagues' pull requests so that both new report columns survive. AI off for the first attempt.

[D2_2_merge_conflict.html](https://sdaiaacademy.github.io/fn-102/labs/D2_2_merge_conflict.html)

- [ ] Take roles and read both branches (4 min)
- [ ] Merge the members branch (3 min)
- [ ] Merge the returns branch and read the conflict (5 min)
- [ ] Resolve so both columns stay, and run the report (8 min)
- [ ] Review, commit and push the merge (5 min)
- [ ] ✱ Stretch: Redo the integration with a rebase on a copy and compare the two graphs

### Session 3: Environments and lock files

#### [day2#s3] Environments and lock files

*Session 3*

- Explain the difference between a declared range and a locked version
- Declare dependencies, pin the interpreter and lock them with one tool
- Rebuild an environment from nothing and compare the output

#### [day2#what-decides-a-run] The same code gives another result when the interpreter or a package differs

*Why "it works on my machine"*

- **The interpreter.** Python 3.11 or 3.14: syntax and the standard library change.
- **The packages.** Which ones, and which version of each: `requirements.txt` says `tabulate`, nothing more.
- **Their dependencies.** pytest alone brings five more packages.

> **The aim of today's lab.** A clean machine installs exactly what yours has, and the report matches byte for byte.

#### [day2#virtual-environments] A virtual environment is a folder with its own Python and packages

*One environment per project*

```bash
# file: terminal
python -m venv .venv          # the standard library way
uv venv                       # the same, with uv
uv sync                       # create it and install the project's packages
uv run python -m loans.report # run inside it, no activation
```

- **Per project.** Two projects can need two versions of one package.
- **Never committed.** `.venv/` is rebuilt from the lock, and holds paths of this machine.

#### [day2#declared-and-locked] pyproject.toml says what you accept; uv.lock says exactly what you got

*Two files, two jobs*

```toml
# file: pyproject.toml
[project]
name = "loans-report"
requires-python = ">=3.12"
dependencies = ["tabulate>=0.10.0"]

[dependency-groups]
dev = ["pytest>=9.2.0"]
```

```toml
# file: uv.lock (an excerpt)
[[package]]
name = "tabulate"
version = "0.10.0"
source = { registry = "https://pypi.org/simple" }
sdist = { url = "...", hash = "sha256:..." }
```

Both are committed. The lock is written by the tool, never by hand.

#### [day2#pinned-interpreter] .python-version pins the interpreter; uv installs it if it is missing

*The interpreter is a dependency too*

```bash
# file: terminal
uv init --bare --name loans-report --python 3.12   # requires-python = ">=3.12"
uv python pin 3.12                                 # writes .python-version
cat .python-version
3.12
```

> **Trap from the lab run.** Without `--python 3.12`, `uv init` took the newest Python on the laptop (3.14) as the lower bound, and the pin to 3.12 then failed.

#### [day2#uv-commands] Five commands cover the life of a locked project

*The commands of the lab*

| Command | Does |
| --- | --- |
| `uv add tabulate` | declares it in pyproject.toml, updates the lock, installs |
| `uv lock` | resolves pyproject.toml into uv.lock |
| `uv sync --locked` | installs exactly the lock; fails if the lock is out of date |
| `uv sync --frozen` | installs the lock without checking it against pyproject.toml |
| `uv run <command>` | runs inside the project's environment, syncing first |

#### [day2#lock-tools-compared] Every lock-file manager does the same three things

*The tool slot, not the tool*

| Job | uv | Poetry | pip-tools |
| --- | --- | --- | --- |
| Declare | `pyproject.toml` | `pyproject.toml` | `requirements.in` |
| Lock | `uv lock` → `uv.lock` | `poetry lock` → `poetry.lock` | `pip-compile` → `requirements.txt` |
| Install exactly | `uv sync --locked` | `poetry install` | `pip-sync` |

`pylock.toml` (PEP 751) is a standard lock format; `uv export --format pylock.toml` writes one.

#### [day2#rebuild-from-nothing] Rebuild in a fresh clone and compare the output byte for byte

*How you know it worked*

```bash
# file: terminal
git clone . ../fresh && cd ../fresh
uv sync --locked > ../install.log 2>&1
uv run --locked python -m loans.report --month 2026-10
cmp output/report-2026-10.csv ../loans-report/output/report-2026-10.csv && echo same
```

- **A clone, not a copy.** Only committed files arrive, as on a colleague's laptop.
- **The evidence.** The lock and the install log: LO5 asks for both.

#### [day2#data-outputs-outside-code] Code and small synthetic data in the repository; real data and outputs outside it

*What the repository holds*

| Kind | Where | Why |
| --- | --- | --- |
| Code, configuration, lock | the repository | the recipe |
| Small synthetic or open sample data | the repository | so a stranger can rebuild and test |
| Real branch logs, borrower records | a data store, read through `LOANS_DATA_DIR` | personal data; size |
| Outputs, environments | ignored; rebuilt | they follow from the rest |

#### [day2#checkpoint-3] Is the version pinned?

*Checkpoint*

**Question:** The analyst's `pyproject.toml` says `dependencies = ["tabulate>=0.10.0"]` and he commits no lock file. The systems administrator installs the project next year. What does he get?

- A. tabulate 0.10.0, as the analyst had
- B. The newest tabulate at that time, which may print differently
- C. Nothing: the install fails without a lock file
- D. The version the analyst installed, recorded in his .venv

#### [day2#lab-2-3] Lock and rebuild

Lab 2.3 · 25 min

Lock the dependencies and rebuild the environment from nothing in a fresh folder, then show that the report there matches byte for byte.

[D2_3_lock_rebuild.html](https://sdaiaacademy.github.io/fn-102/labs/D2_3_lock_rebuild.html)

- [ ] See what is unpinned (4 min)
- [ ] Declare the dependencies and pin Python (6 min)
- [ ] Lock, and read the lock file (4 min)
- [ ] Rebuild from nothing in a fresh clone (7 min)
- [ ] Compare the outputs and keep the install log (4 min)
- [ ] ✱ Stretch: Export the lock as pylock.toml or requirements.txt for someone who uses pip

### Session 4: Secrets and large files

#### [day2#s4] Secrets and large files

*Session 4*

- Find a secret and a data dump anywhere in a repository's history
- Rotate a leaked key before rewriting history
- Add a hook that blocks the same mistake next time

#### [day2#where-leaks-hide] Four kinds of thing leak into a project, often without anyone noticing

*The six seeded problems of Lab 2.4, by kind*

- **Secrets.** A catalogue key in a settings file; a mailer password in `.env`.
- **Personal data.** A borrower export; borrower records in a run log.
- **Large outputs.** A 2.1 MB file of every month's output.
- **Machine paths.** `cd D:/LibraryShare/...` in a script.

#### [day2#history-keeps-everything] A file deleted in a later commit is still in every earlier one

*Why deleting is not enough*

```bash
# file: git log --oneline (start/2.4)
b60dfac Add the course secret scanner
e1941b8 Delete the borrower export
f4d74e9 Remove the settings file from the repository
...
f2797f9 Add the borrower export for the overdue letters
aae981d First version of the loans report
```

```bash
# file: terminal
git show aae981d:config/settings.ini | grep api_key    # the key, still there
```

#### [day2#rotate-then-clean] Rotate the secret first, then clean history, then block a repeat

*The order of the fix*

1. **1 · Rotate** revoke the key; issue a new one into a secret store
2. **2 · Clean** remove the files from every commit
3. **3 · Verify** search all history again
4. **4 · Block** a hook and the host's scanning

> **Why rotation comes first.** Rewriting history cannot reach copies that already exist. A revoked key is useless in all of them.

#### [day2#filter-repo] git-filter-repo removes paths from every commit; every id after them changes

*Rewriting history, once, on purpose*

```bash
# file: terminal
uvx --from git-filter-repo git-filter-repo --invert-paths \
  --path config/settings.ini --path exports/borrowers_2026-10.csv --force
git rev-list --all -- config/settings.ini      # nothing
git remote add origin ../hub/loans-report.git
git push --force origin main
```

- **It removes origin.** On purpose, so a rewrite is not pushed by accident.
- **Everyone re-clones.** Old clones still hold the old commits.

#### [day2#hooks-block-repeats] A pre-commit hook scans what you are about to commit, and can refuse it

*Making the mistake hard to repeat*

```bash
# file: .githooks/pre-commit
#!/bin/sh
exec uv run --quiet tools/scan_secrets.py --staged
```

```yaml
# file: .pre-commit-config.yaml
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.30.1
    hooks:
      - id: gitleaks
```

- **On your laptop.** `git config core.hooksPath .githooks`; or the pre-commit framework with gitleaks.
- **On the host.** Secret scanning and push protection refuse a push that carries a known kind of key.

#### [day2#public-repository-is-publication] A public repository is publication: only data classified Public may be in it

*The national rules behind it*

- **Data Classification Policy.** Four levels: Top Secret, Secret, Restricted, Public. Data is Public only when its disclosure has no impact. The policy names encryption keys among its Top Secret examples.
- **Personal Data Protection Law.** Borrowers' names and phone numbers are personal data: a dump in a repository is a disclosure to be reported, not only a file to delete.

> **For the capstone.** Your repository is public: its data is synthetic or open, and nothing else.

#### [day2#large-outputs] A large output in a commit makes every clone pay for it, for ever

*The third kind of leak*

```bash
# file: terminal
git rev-list --objects --all | git cat-file --batch-check='%(objectsize) %(rest)' | sort -rn | head -n 3
2100034 output/loans_all_months.csv
72676 data/raw/loans-2026-10.log
61712 data/raw/loans-2026-09.log
```

> **Fix.** `git rm --cached` it, ignore `output/`, and rebuild it with the report. If it is already pushed, removing it from history is the same filter-repo step.

#### [day2#checkpoint-4] A key has been in the history since August

*Checkpoint*

**Question:** The data protection officer finds the catalogue key in a commit from August. Several colleagues have cloned the repository since. What comes first?

- A. Delete the key from the file in a new commit
- B. Rewrite history with git-filter-repo and force-push
- C. Revoke the key and issue a new one
- D. Add a pre-commit hook that blocks keys

#### [day2#lab-2-4] Leaks out of history

Lab 2.4 · 25 min

Find a seeded key and a data dump in history, rotate the key and remove both from every commit, after listing all six seeded problems with a fix for each.

[D2_4_leaks_history.html](https://sdaiaacademy.github.io/fn-102/labs/D2_4_leaks_history.html)

- [ ] Audit the repository for six problems (7 min)
- [ ] Rotate the key (3 min)
- [ ] Remove the key file and the dump from every commit (7 min)
- [ ] Verify that nothing is left (3 min)
- [ ] Add a hook that blocks a repeat (5 min)
- [ ] ✱ Stretch: Configure gitleaks with pre-commit and compare what it finds with the course scanner

#### [day2#wrap-up] Three things from today

*Day 2 · What to keep*

- **Branch, request, answer.** One change per branch; a description with a command; review comments answered by commits.
- **Keep both sides.** A conflict is two intents; the resolution keeps both and is checked by running it.
- **Lock and clean.** Declare, lock, rebuild from nothing; rotate before you rewrite, then block a repeat.

#### [day2#next] Tomorrow the report gets tests, a pipeline and a README of results

*Before Day 3*

- Choose your capstone: your own small project with synthetic or open data, or the loans report plus one metric
- If it is your own: create its repository tonight, with an ignore file and a lock
- Read `labs/capstone/README.md`: the rubric and how the defence runs

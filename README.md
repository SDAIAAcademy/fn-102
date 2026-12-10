<!-- academy:title -->
# Command Line, Git and Reproducible Projects

سطر الأوامر وGit والمشاريع القابلة لإعادة الإنتاج

Data & AI Foundations Track · SDAIA Academy · FN-102 · Level 100

Turn a fragile analysis folder into a project another person can rebuild, review and trust

Participants take a working but fragile analysis project and make it something another person can rebuild, review and trust. The case is a fictional public library network whose monthly loans report sits in one folder with hard-coded paths, no history, unpinned packages and a key in a configuration file. Over three days they script the shell, put the project under version control, review and merge through pull requests, lock the environment, add tests that run on every push, and write a README that reports measured results. A peer then rebuilds it on a clean machine.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/fn-102/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Explain what a commit, a branch, a merge and a pull request record, and how each can be undone safely, given a printed history graph of a shared repository and three described mistakes | Awareness | an annotated graph naming the commit to restore and the command to use for each mistake |
| LO2 | Identify where secrets, personal data, large outputs and machine-specific paths leak into a project, given a seeded repository | Awareness | a findings list that matches at least five of six seeded problems, with the fix for each |
| LO3 | Use shell pipelines, redirection and exit codes to inspect and summarise files without writing a program, given a folder of synthetic loan logs | Applied | a script of five commands whose outputs match the reference counts |
| LO4 | Use branches, pull requests and review comments to integrate a change, resolving a merge conflict without losing either side's work, given a shared repository worked on in teams of three | Applied | a merged pull request with review comments answered and a readable history |
| LO5 | Configure a project environment with declared dependencies and a lock file so that it installs identically on a clean machine, given the library project with unpinned packages | Applied | a lock file and an install log from a second machine that runs the report unchanged |
| LO6 | Implement tests that run in continuous integration and a README that reports measured results with the command that produced them, given the report's calculation functions | Applied | a passing pipeline, a failing run on a seeded defect, and a README a peer follows to reproduce the same numbers |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Shell and history | Working in the shell; Pipelines over text; First commits; Reading and undoing history | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Collaborate and lock | Branches and pull requests; Merge conflicts; Environments and lock files; Secrets and large files | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Test, automate, report | Tests for calculations; Continuous integration; A README that reports results; Reproduction from a README | [`slides/day3.html`](slides/day3.html) |
| Capstone | Capstone: a reproducible repository and its defence |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**Sanabel Public Library Network.** Sanabel Public Library Network is a fictional network of six branch libraries whose monthly loans report lives in one analyst's folder: a drive path in the configuration, no history, unpinned packages, an access key in a settings file and a dump of borrower records beside the code. Participants make it reproducible: they script the shell over the loan logs, put the report under Git, review and merge through pull requests, lock the environment, clean the history, add tests that run on every push and write a README whose numbers a colleague reproduces. All data is synthetic and generated with a fixed seed.

<!-- academy:labs -->
## Labs

Every lab is a page in `labs/`, opened from the course page and from the lab slide of its session.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | Three faults in the project tree | [`D1_1_three_faults.html`](labs/D1_1_three_faults.html) |
| 1.2 | Day 1 · Session 2 | One pipeline per question | [`D1_2_loan_pipelines.html`](labs/D1_2_loan_pipelines.html) |
| 1.3 | Day 1 · Session 3 | Five small commits | [`D1_3_first_commits.html`](labs/D1_3_first_commits.html) |
| 1.4 | Day 1 · Session 4 | Recover and revert | [`D1_4_recover_revert.html`](labs/D1_4_recover_revert.html) |
| 2.1 | Day 2 · Session 1 | A pull request for the overdue rate | [`D2_1_pull_request.html`](labs/D2_1_pull_request.html) |
| 2.2 | Day 2 · Session 2 | Both changes survive | [`D2_2_merge_conflict.html`](labs/D2_2_merge_conflict.html) |
| 2.3 | Day 2 · Session 3 | Lock and rebuild | [`D2_3_lock_rebuild.html`](labs/D2_3_lock_rebuild.html) |
| 2.4 | Day 2 · Session 4 | Leaks out of history | [`D2_4_leaks_history.html`](labs/D2_4_leaks_history.html) |
| 3.1 | Day 3 · Session 1 | Tests for the rates | [`D3_1_rate_tests.html`](labs/D3_1_rate_tests.html) |
| 3.2 | Day 3 · Session 2 | A pipeline on every push | [`D3_2_ci_pipeline.html`](labs/D3_2_ci_pipeline.html) |
| 3.3 | Day 3 · Session 3 | Results with their command | [`D3_3_results_readme.html`](labs/D3_3_results_readme.html) |
| 3.4 | Day 3 · Session 4 | Rebuild from the README alone | [`D3_4_reproduce_readme.html`](labs/D3_4_reproduce_readme.html) |
<!-- /academy:labs -->

## Capstone

The participant's own small project, or the library report extended with one new metric, submitted as a public repository with a lock file, passing continuous integration and a README of measured results; assessed by a peer reproduction and a ten-minute defence in which the participant undoes a change and resolves a conflict on request

**Submission:** A public repository link (GitHub, or the cohort's Forgejo or GitLab when it uses one) with a lock file, a passing pipeline, the history and review of at least one merged pull request, and a README of measured results with the command that produced them. Capstone data must be synthetic or open.

The brief, the capstone day and the follow-up task are in [`labs/capstone/README.md`](labs/capstone/README.md); the kickoff is at the end of Day 3.

## Assessment

| Part | Weight |
|---|---|
| Supervised check, AI off: shell and version-control tasks in a sandboxed terminal, and a history graph to read | 30% |
| Capstone repository: peer reproduction 30, history and review 20, tests and continuous integration 25, README with measured results 25 | 50% |
| Live defence: four minutes on the repository, six minutes of an undo and a conflict the assessor chooses | 20% |

Passing: 70% overall, at least 60% on the supervised check, and a peer reproduction that succeeds after at most one round of fixes. The commit and review history is read, the peer reproduction is logged in issues, and the defence uses commands the assessor chooses.

Every session ends its teaching with a checkpoint in the deck. Practice questions, several per outcome, are in [`assessments/bank.json`](assessments/bank.json); they are for practice, not for the supervised check.

**AI policy.** AI off for the supervised check and for the first attempt at the history and conflict labs (1.4 and 2.2). AI as a tutor in the other labs: it explains commands, the participant runs them. AI allowed in the capstone, provided the participant performs every step live in the defence.

## Running the labs

The labs are pages in a terminal course: Git, Bash (Git Bash on Windows) and uv on a laptop, with a network connection for the first package install. No model, no key and no account is needed. [`labs/README.md`](labs/README.md) has the setup check and the quick start: `uv run labs/kit/setup.py` builds a workspace beside the course with a tagged starting state for every lab, and `lab.py start` and `lab.py check` hand out and check each one. The steps that need a Git host (a pull request, a pipeline run, an issue) use the cohort's host when there is one, and a local hub and a local runner when there is not.

Pre-work, with the entry quiz, is in [`labs/prework/README.md`](labs/prework/README.md). Trainers find one solution script per lab and an answer key in `labs/solutions/`; `bash labs/solutions/run_all.sh` replays all twelve labs from a fresh workspace.

## Repository layout

| Path | What it holds |
|---|---|
| `course.json` | the course manifest: outcomes, units, sessions, labs, capstone |
| `slides/` | one deck per day and the capstone deck |
| `labs/` | the twelve lab pages, the starter kit (`kit/`), the solutions, the pre-work and the capstone brief |
| `labs/_tools/prepare_data.py` | regenerates the synthetic data of the case with a fixed seed |
| `assessments/bank.json` | practice questions mapped to the outcomes |

Build and check with the engine: `node academy.mjs build --strict` and `node academy.mjs check`.

## Prerequisites

- FN-101 Python for Data and AI Work
- Opens a terminal and runs a Python script with arguments

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Version control and hosting:** Git with Forgejo or Gitea, Git with GitLab or GitHub
- **Shell:** Bash or Zsh, Git Bash or a Linux subsystem on Windows
- **Environment and lock-file manager:** uv, Poetry, pip-tools
- **Test runner:** pytest, unittest
- **Continuous integration:** Forgejo Actions, GitLab CI, GitHub Actions
- **Secret scanning and hooks:** gitleaks with pre-commit, the host's built-in secret scanning
<!-- /academy:tools -->

<!-- academy:sources -->
## Sources

### Shell and Git

- [GNU Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html)
- [Pro Git, second edition](https://git-scm.com/book/en/v2)
- [git revert documentation](https://git-scm.com/docs/git-revert)
- [git restore documentation](https://git-scm.com/docs/git-restore)
- [gitignore documentation](https://git-scm.com/docs/gitignore)
- [GitHub Docs: Generating a new SSH key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)

### Environments and lock files

- [uv: Locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/)
- [uv: Project structure and files](https://docs.astral.sh/uv/concepts/projects/layout/)
- [Python docs: venv](https://docs.python.org/3/library/venv.html)
- [Python Packaging User Guide: pylock.toml specification](https://packaging.python.org/en/latest/specifications/pylock-toml/)
- [Poetry: Basic usage](https://python-poetry.org/docs/basic-usage/)
- [pip-tools documentation](https://pip-tools.readthedocs.io/en/stable/)

### Tests and continuous integration

- [pytest documentation](https://docs.pytest.org/en/stable/)
- [uv: Using uv in GitHub Actions](https://docs.astral.sh/uv/guides/integration/github/)
- [Forgejo Actions overview](https://forgejo.org/docs/latest/user/actions/overview/)
- [Gitea Actions overview](https://docs.gitea.com/usage/actions/overview)
- [GitHub Actions: Workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions)
- [GitLab CI/CD](https://docs.gitlab.com/ci/)

### Secrets and releases

- [GitHub Docs: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- [GitHub Docs: About push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection)
- [git-filter-repo](https://github.com/newren/git-filter-repo)
- [gitleaks](https://github.com/gitleaks/gitleaks)
- [pre-commit](https://pre-commit.com/)
- [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/)
- [Semantic Versioning 2.0.0](https://semver.org/)

### National references

- [SDAIA: Data Classification Policy](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf)
- [SDAIA: Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [SDAIA: Implementing Regulation of the Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [SDAIA: Academic Programs Standards Framework](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/Academic-Programs-Standards-Framework-Q3.pdf)
<!-- /academy:sources -->

### How the national references are used

- The Data Classification Policy and the Personal Data Protection Law frame Lab 2.4 and the capstone rule that a public repository is publication: the borrower export is personal data, and capstone data must be synthetic or open.
- The Academic Programs Standards Framework maps the course to its units SDF-Practices (Software Development Practices) and SE-Tools (Tools and Environments).

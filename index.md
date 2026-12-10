---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.1.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/index.html"
---

# Command Line, Git and Reproducible Projects

سطر الأوامر وGit والمشاريع القابلة لإعادة الإنتاج

Data & AI Foundations Track · 3 teaching days + capstone day · 21 hours · Level 100

Turn a fragile analysis folder into a project another person can rebuild, review and trust

Participants take a working but fragile analysis project and make it something another person can rebuild, review and trust. The case is a fictional public library network whose monthly loans report sits in one folder with hard-coded paths, no history, unpinned packages and a key in a configuration file. Over three days they script the shell, put the project under version control, review and merge through pull requests, lock the environment, add tests that run on every push, and write a README that reports measured results. A peer then rebuilds it on a clean machine.

**Who it is for:** Beginners. Graduates and career changers entering the AI Engineering or Data Science track; computing and data graduates who pass the placement test skip the courses it covers.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**Sanabel Public Library Network.** Sanabel Public Library Network is a fictional network of six branch libraries whose monthly loans report lives in one analyst's folder: a drive path in the configuration, no history, unpinned packages, an access key in a settings file and a dump of borrower records beside the code. Participants make it reproducible: they script the shell over the loan logs, put the report under Git, review and merge through pull requests, lock the environment, clean the history, add tests that run on every push and write a README whose numbers a colleague reproduces. All data is synthetic and generated with a fixed seed.

## The course

### Day 1: Shell and history

Slides: https://sdaiaacademy.github.io/fn-102/slides/day1.md

- **Session 1: Working in the shell**
  - Navigate a project tree with absolute and relative paths
  - Read a permission error and change a file's permissions
  - Set an environment variable for one command and for a session
  - [Lab 1.1: Three faults in the project tree (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D1_1_three_faults.html)
- **Session 2: Pipelines over text**
  - Chain filters with pipes to answer a counting question
  - Redirect output and errors to files
  - Use exit codes to make a script stop or continue
  - [Lab 1.2: One pipeline per question (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D1_2_loan_pipelines.html)
- **Session 3: First commits**
  - Explain what the working tree, the staging area and a commit each hold
  - Write an ignore file for outputs, caches, dumps and secrets
  - Make small commits with messages that say why
  - [Lab 1.3: Five small commits (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D1_3_first_commits.html)
- **Session 4: Reading and undoing history**
  - Read a history graph and name what each commit changed
  - Find the commit that removed a function and restore it
  - Undo a pushed commit with revert instead of reset
  - [Lab 1.4: Recover and revert (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D1_4_recover_revert.html)

### Day 2: Collaborate and lock

Slides: https://sdaiaacademy.github.io/fn-102/slides/day2.md

- **Session 1: Branches and pull requests**
  - Create a branch, commit on it and push it to a remote
  - Write a pull request description a reviewer can act on
  - Answer review comments with new commits, not new branches
  - [Lab 2.1: A pull request for the overdue rate (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D2_1_pull_request.html)
- **Session 2: Merge conflicts**
  - Explain how a three-way merge uses the common ancestor
  - Read conflict markers and resolve them by hand
  - Verify after a merge that both changes still work
  - [Lab 2.2: Both changes survive (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D2_2_merge_conflict.html)
- **Session 3: Environments and lock files**
  - Explain the difference between a declared range and a locked version
  - Declare dependencies, pin the interpreter and lock them with one tool
  - Rebuild an environment from nothing and compare the output
  - [Lab 2.3: Lock and rebuild (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D2_3_lock_rebuild.html)
- **Session 4: Secrets and large files**
  - Find a secret and a data dump anywhere in a repository's history
  - Rotate a leaked key before rewriting history
  - Add a hook that blocks the same mistake next time
  - [Lab 2.4: Leaks out of history (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D2_4_leaks_history.html)

### Day 3: Test, automate, report

Slides: https://sdaiaacademy.github.io/fn-102/slides/day3.md

- **Session 1: Tests for calculations**
  - Write unit tests that state an expected value
  - Build small synthetic test data by hand
  - Turn an edge case into a failing test before fixing it
  - [Lab 3.1: Tests for the rates (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D3_1_rate_tests.html)
- **Session 2: Continuous integration**
  - Read a workflow file: trigger, runner, steps
  - Write a pipeline that installs from the lock file and runs the tests
  - Read a failing run and find the failing test
  - [Lab 3.2: A pipeline on every push (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D3_2_ci_pipeline.html)
- **Session 3: A README that reports results**
  - Write rebuild steps that start from a clean clone
  - Report a result together with the command that produced it
  - Record a release in a change log and a tag
  - [Lab 3.3: Results with their command (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D3_3_results_readme.html)
- **Session 4: Reproduction from a README**
  - Rebuild a project from its README alone
  - Write an issue with the step, the command, the output and the expected result
  - Plan the capstone repository against the rubric
  - [Lab 3.4: Rebuild from the README alone (25 min)](https://sdaiaacademy.github.io/fn-102/labs/D3_4_reproduce_readme.html)

### Capstone: Capstone: a reproducible repository and its defence

Slides: https://sdaiaacademy.github.io/fn-102/slides/capstone.md

## Capstone

The participant's own small project, or the library report extended with one new metric, submitted as a public repository with a lock file, passing continuous integration and a README of measured results; assessed by a peer reproduction and a ten-minute defence in which the participant undoes a change and resolves a conflict on request

**What you submit:** A public repository link (GitHub, or the cohort's Forgejo or GitLab when it uses one) with a lock file, a passing pipeline, the history and review of at least one merged pull request, and a README of measured results with the command that produced them. Capstone data must be synthetic or open.

**Rubric:**

- Peer reproduction: 30%
- History and review: 20%
- Tests and continuous integration: 25%
- README with measured results: 25%

## Outcomes

- **LO1** Explain what a commit, a branch, a merge and a pull request record, and how each can be undone safely, given a printed history graph of a shared repository and three described mistakes (Awareness) Evidence: an annotated graph naming the commit to restore and the command to use for each mistake
- **LO2** Identify where secrets, personal data, large outputs and machine-specific paths leak into a project, given a seeded repository (Awareness) Evidence: a findings list that matches at least five of six seeded problems, with the fix for each
- **LO3** Use shell pipelines, redirection and exit codes to inspect and summarise files without writing a program, given a folder of synthetic loan logs (Applied) Evidence: a script of five commands whose outputs match the reference counts
- **LO4** Use branches, pull requests and review comments to integrate a change, resolving a merge conflict without losing either side's work, given a shared repository worked on in teams of three (Applied) Evidence: a merged pull request with review comments answered and a readable history
- **LO5** Configure a project environment with declared dependencies and a lock file so that it installs identically on a clean machine, given the library project with unpinned packages (Applied) Evidence: a lock file and an install log from a second machine that runs the report unchanged
- **LO6** Implement tests that run in continuous integration and a README that reports measured results with the command that produced them, given the report's calculation functions (Applied) Evidence: a passing pipeline, a failing run on a seeded defect, and a README a peer follows to reproduce the same numbers

## Tools

- **Version control and hosting:** Git with Forgejo or Gitea, Git with GitLab or GitHub
- **Shell:** Bash or Zsh, Git Bash or a Linux subsystem on Windows
- **Environment and lock-file manager:** uv, Poetry, pip-tools
- **Test runner:** pytest, unittest
- **Continuous integration:** Forgejo Actions, GitLab CI, GitHub Actions
- **Secret scanning and hooks:** gitleaks with pre-commit, the host's built-in secret scanning

## Prerequisites

- FN-101 Python for Data and AI Work
- Opens a terminal and runs a Python script with arguments
- Setup: a laptop with Git, a Bash shell (Git Bash on Windows) and uv. Run the setup check of Day 1 before the course; see labs/README.md. Nothing downloads a model and no lab needs a key.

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

---

SDAIA Academy · Data & AI Foundations Track · Command Line, Git and Reproducible Projects

Course version 2027.1.0 · engine 1.0.0 · built 2026-12-09 · commit 1e981af

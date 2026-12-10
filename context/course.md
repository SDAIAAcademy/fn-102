---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.1.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/"
---

# Command Line, Git and Reproducible Projects

Turn a fragile analysis folder into a project another person can rebuild, review and trust

Participants take a working but fragile analysis project and make it something another person can rebuild, review and trust. The case is a fictional public library network whose monthly loans report sits in one folder with hard-coded paths, no history, unpinned packages and a key in a configuration file. Over three days they script the shell, put the project under version control, review and merge through pull requests, lock the environment, add tests that run on every push, and write a README that reports measured results. A peer then rebuilds it on a clean machine.

- **Audience:** Beginners. Graduates and career changers entering the AI Engineering or Data Science track; computing and data graduates who pass the placement test skip the courses it covers.
- **Prerequisites:** FN-101 Python for Data and AI Work; Opens a terminal and runs a Python script with arguments; Setup: a laptop with Git, a Bash shell (Git Bash on Windows) and uv. Run the setup check of Day 1 before the course; see labs/README.md. Nothing downloads a model and no lab needs a key.
- **Case study:** Sanabel Public Library Network: Sanabel Public Library Network is a fictional network of six branch libraries whose monthly loans report lives in one analyst's folder: a drive path in the configuration, no history, unpinned packages, an access key in a settings file and a dump of borrower records beside the code. Participants make it reproducible: they script the shell over the loan logs, put the report under Git, review and merge through pull requests, lock the environment, clean the history, add tests that run on every push and write a README whose numbers a colleague reproduces. All data is synthetic and generated with a fixed seed.

## Outcomes

- LO1 (Awareness): Explain what a commit, a branch, a merge and a pull request record, and how each can be undone safely, given a printed history graph of a shared repository and three described mistakes
- LO2 (Awareness): Identify where secrets, personal data, large outputs and machine-specific paths leak into a project, given a seeded repository
- LO3 (Applied): Use shell pipelines, redirection and exit codes to inspect and summarise files without writing a program, given a folder of synthetic loan logs
- LO4 (Applied): Use branches, pull requests and review comments to integrate a change, resolving a merge conflict without losing either side's work, given a shared repository worked on in teams of three
- LO5 (Applied): Configure a project environment with declared dependencies and a lock file so that it installs identically on a clean machine, given the library project with unpinned packages
- LO6 (Applied): Implement tests that run in continuous integration and a README that reports measured results with the command that produced them, given the report's calculation functions

## Day 1: Shell and history

Paths, pipelines and the first history of the loans report

#### [day1#title] Shell and history

*SDAIA Academy · Command Line, Git and Reproducible Projects*

Day 1: Paths, pipelines and the first history of the loans report

Data & AI Foundations Track · 3 teaching days + capstone day · 4 sessions · 4 labs · FN-102

#### [day1#three-days-one-report] Three days to make one fragile report something others can rebuild and trust

*The course at a glance*

- **Day 1 · Shell and history.** Paths and permissions, pipelines over the logs, first commits, undoing history.
- **Day 2 · Collaborate and lock.** Pull requests, merge conflicts, a lock file, secrets out of history.
- **Day 3 · Test, automate, report.** Tests, a pipeline on every push, a README of measured results, a reproduction.

> **Capstone day.** Your own repository, rebuilt by a classmate from its README, and a ten-minute defence in which you undo a change and resolve a conflict on request.

#### [day1#how-we-work] You type every command; every lab starts from a tagged checkpoint

*How this course works*

- **Hands on the keys.** Twelve 25-minute labs in a terminal. No notebook hides the tool.
- **Start from start/\<lab>.** `lab.py start 2.3` gives everyone the same starting state, whatever happened in 2.2.
- **Check your evidence.** `lab.py check 2.3` says what is there and what is missing.

> **AI policy.** AI off for the supervised check and for the first attempt at the history lab (1.4) and the conflict lab (2.2). In the other labs an assistant may explain a command or an error; you type the commands. In the capstone, anything goes, as long as you can do every step live.

#### [day1#sanabel-library-network] Sanabel Public Library Network and its monthly loans report

*One case study all week*

Six branch libraries, BR01 to BR06. Every month the branch terminals log each loan, renewal and return, and one analyst turns the logs into a report.

- **The logs.** August to October 2026: 3,580 events in three files, one line per event.
- **The report.** Loans, renewal rate, loans per member, per branch. A small Python package.
- **The folder.** A drive path, no history, unpinned packages, a key in a settings file, borrower records beside the code.

#### [day1#sanabel-people] Four roles care about this report, for four different reasons

*Who is who*

| Role | What they need |
| --- | --- |
| **Head of branch services** | Numbers she can trust every month |
| **The analyst who built it** | To go on leave without the report stopping |
| **Systems administrator** | A Git host and a runner he can support |
| **Data protection officer** | No borrower record where it does not belong |

#### [day1#setup-check] Three tools, one workspace, one command to prove each

*Before the first lab*

```bash
# file: terminal
git --version          # 2.40 or later
bash --version         # Git Bash on Windows
uv --version           # 0.9 or later
git config user.name   # prints your name

git clone https://github.com/SDAIAAcademy/fn-102
cd fn-102
uv run labs/kit/setup.py
cd ../sanabel-labs
uv run lab.py start 1.1
```

- **The workspace.** `sanabel-labs/` beside the course: a checkpoints repository and `lab.py`.
- **Same ids everywhere.** Fixed authors and dates: `start/1.4` is `c755138` on every laptop, as on these slides.

#### [day1#agenda] Shell and history

*Today*

- **Session 1 · Working in the shell**: Paths, the working folder, permissions and environment variables, on the loans report as it was found
- **Session 2 · Pipelines over text**: Streams, pipes, redirection, filters and exit codes over three months of loan logs
- **Session 3 · First commits**: The working tree, the staging area and commits, with an ignore file that keeps outputs, dumps and keys out
- **Session 4 · Reading and undoing history**: Reading the graph, finding the commit that changed a line, restoring and reverting without rewriting shared history

### Session 1: Working in the shell

#### [day1#s1] Working in the shell

*Session 1*

- Navigate a project tree with absolute and relative paths
- Read a permission error and change a file's permissions
- Set an environment variable for one command and for a session

#### [day1#shell-is-a-conversation] The shell reads a command, runs a program, and prints what it said

*What the terminal is*

```bash
# file: terminal
$ ls -l data/raw
-rw-r--r-- 1 analyst staff 48250 loans-2026-08.log
-rw-r--r-- 1 analyst staff 61712 loans-2026-09.log
-rw-r--r-- 1 analyst staff 72676 loans-2026-10.log
```

- **ls** is the program, **-l** an option, **data/raw** an argument
- The shell (Bash, Zsh, Git Bash) only finds and starts programs
- What you type can be saved, repeated and reviewed; a click cannot

> **Why it matters here.** Every step of a reproducible project is a command someone else can run.

#### [day1#paths-absolute-relative] An absolute path starts at the root; a relative path starts where you are

*Where a file is*

```bash
# file: loans-report/
loans-report/
├── config/settings.ini
├── data/raw/loans-2026-10.log
├── loans/report.py
├── output/report-2026-10.csv
└── scripts/run_report.sh
```

| Written | Means |
| --- | --- |
| `/srv/sanabel/loans-report` | absolute: the same from anywhere, on this machine only |
| `data/raw` | relative to the working folder |
| `..` and `.` | the folder above, this folder |
| `~` | your home folder |

#### [day1#working-folder-decides] A relative path in a script is read from where you ran it, not from where the script is

*The first fault of Lab 1.1, explained*

```bash
# file: scripts/run_report.sh
#!/usr/bin/env bash
# Run it from the scripts folder
cd ..
uv run --with-requirements requirements.txt \
  python -m loans.report --month "$1"
```

- **From scripts/.** `cd ..` lands in loans-report. It works.
- **From loans-report/.** `cd ..` lands above the project: "File not found: requirements.txt".
- **The fix.** `cd "$(dirname "$0")/.."`: go from the script's own place.

#### [day1#permissions-rwx] Ten characters say who may read, write and run a file

*Reading ls -l*

```bash
# file: terminal
$ ls -l output/report-2026-10.csv
-r--r--r-- 1 analyst staff 113 output/report-2026-10.csv
$ chmod u+w output/report-2026-10.csv
$ ls -l output/report-2026-10.csv
-rw-r--r-- 1 analyst staff 113 output/report-2026-10.csv
```

- **r w x.** Read, write, execute, for the owner, the group, everyone else.
- **chmod.** `u+w` adds write for the owner; `+x` makes a script runnable.
- **The symptom.** Python says `PermissionError: [Errno 13]`.

#### [day1#environment-variables] An environment variable passes a setting to every program you start

*Settings that are not in a file*

```bash
# file: terminal
# for one command only
LOANS_DATA_DIR=data/raw uv run ... --month 2026-10

# for the rest of this terminal session
export LOANS_DATA_DIR=data/raw
echo "$LOANS_DATA_DIR"
unset LOANS_DATA_DIR

echo "$PATH"   # where the shell looks for programs
```

- **In the report.** `report.py` reads `LOANS_DATA_DIR` first, then `data_dir` of the settings.
- **Good for.** What differs per machine or must not be committed: a data folder, a key.

#### [day1#machine-specific-paths] A path of one computer in a shared file is a fault waiting for the next person

*The first leak of the week*

```ini
# file: config/settings.ini
[paths]
# where the branch logs are copied every month
data_dir = D:/LibraryShare/loans/raw
```

- **What it leaks.** The layout of the analyst's computer, and a report that runs nowhere else: `FileNotFoundError`.
- **The rule.** Paths in a project are relative to the project. What differs per machine comes from the environment.

#### [day1#ssh-keys-preview] An SSH key pair proves who you are without a password crossing the network

*Remote login, for Day 2*

```bash
# file: terminal
ssh-keygen -t ed25519 -C "you@sanabel.example"
cat ~/.ssh/id_ed25519.pub     # the public half: give it out
ssh -T git@your-git-host      # test the login
```

- **Public key.** Pasted into the Git host's settings, or a server's `authorized_keys`.
- **Private key.** Never leaves your laptop, never enters a repository. Protect it with a passphrase.

#### [day1#checkpoint-1] Where does the relative path land?

*Checkpoint*

**Question:** You are in `loans-report` and run `bash scripts/run_report.sh 2026-10`. The script's first command is `cd ..`. Where is the script now?

- A. In `loans-report`, the folder above `scripts`
- B. In `scripts`, because cd only moves your terminal
- C. In the folder above `loans-report`
- D. In your home folder

#### [day1#lab-1-1] Three faults in the project tree

Lab 1.1 · 25 min

Navigate the report's project tree and fix three seeded faults: a drive path, a read-only output, a script tied to one folder.

[D1_1_three_faults.html](https://sdaiaacademy.github.io/fn-102/labs/D1_1_three_faults.html)

- [ ] Start the lab and look around with pwd, ls and cd (4 min)
- [ ] Run the report as its README says, and read the error (4 min)
- [ ] Fault 1: a drive path in the configuration (6 min)
- [ ] Fault 2: a read-only output file (4 min)
- [ ] Fault 3: a script that runs from one folder only (5 min)
- [ ] Run it from another folder to prove the fixes (2 min)
- [ ] ✱ Stretch: Give run_report.sh a shebang and the executable bit, and compare ls -l before and after

### Session 2: Pipelines over text

#### [day1#s2] Pipelines over text

*Session 2*

- Chain filters with pipes to answer a counting question
- Redirect output and errors to files
- Use exit codes to make a script stop or continue

#### [day1#three-streams] Every program has one input and two outputs

*What a program reads and writes*

1. **stdin** what comes in: the keyboard, a file, a pipe
2. **the program** `grep`, `sort`, `python`
3. **stdout** the results
4. **stderr** the errors, kept apart

> **Why two outputs.** You can save the results to a file and still see the errors on the screen.

#### [day1#redirection] Redirection decides where each stream goes

*Sending output somewhere else*

| Written | Does | Example |
| --- | --- | --- |
| `>` | stdout into a file, replacing it | `bash counts.sh > counts.txt` |
| `>>` | stdout added to the end of a file | `date >> runs.log` |
| `2>` | stderr into a file | `uv sync 2> install.log` |
| `> f 2>&1` | both into one file | `uv sync --locked > install.log 2>&1` |
| `<` | a file as stdin | `wc -l < data/raw/loans-2026-10.log` |

#### [day1#pipes-small-tools] A pipe makes one program's output the next one's input

*Joining programs*

1. **grep -h '|LOAN|'** keep the loan lines
2. **cut -c1-7** keep the month
3. **sort** equal months together
4. **uniq -c** count each run

```bash
# file: output
    613 2026-08
    567 2026-09
    640 2026-10
```

#### [day1#filters-toolkit] Eight small tools answer most questions about a text file

*The filters of Lab 1.2*

| Tool | Does | On the logs |
| --- | --- | --- |
| `head`, `wc -l` | first lines; line count | `head -n 5 loans-2026-10.log` |
| `grep` | lines that match; `-c` counts, `-v` inverts, `-h` drops file names | `grep -c '\|LOAN\|'` |
| `cut` | fields (`-d'\|' -f2`) or characters (`-c1-7`) | the branch, the month |
| `tr` | replace characters | `tr 'a-z' 'A-Z'` |
| `sort`, `uniq -c` | order; count equal neighbours | loans per branch |
| `awk -F'\|'` | fields and conditions | `'NF != 6'`: wrong field count |

#### [day1#read-the-data-first] Raw logs always hold lines that are not data

*Look before you count*

```bash
# file: data/raw/loans-2026-08.log
date|branch|event|item|member|due
2026-08-01|BR01|LOAN|IT-000058|M-10193|2026-08-22
2026-08-02|br04|LOAN|IT-000391|M-10088|2026-08-23
# terminal BR02 restarted, buffer flushed
2026-08-10|BR01|RETURN|IT-000125|M-10457|2026-08-22|late fee waived
```

- **A header.** At the top of every file.
- **br04.** An old terminal wrote lower case: 134 lines in August.
- **Bad lines.** Comments, a seventh field, a truncated line.

#### [day1#sort-before-uniq] uniq counts runs of equal lines, so sort first

*The classic trap, measured on the October log*

- **178** rows from `cut -f2 | uniq -c`
- **6** rows from `cut -f2 | sort | uniq -c`

The log is in date order, so the branches interleave: BR01, BR02, BR01 again. Without `sort`, every change of branch starts a new count.

#### [day1#exit-codes] Every command ends with a number: 0 means success

*How a program says it worked*

```bash
# file: terminal
$ grep -c '|LOAN|' data/raw/loans-2026-10.log
640
$ echo $?
0
$ grep -c '|LOST|' data/raw/loans-2026-10.log
0
$ echo $?
1
```

- **Chain on success.** `uv sync && uv run pytest`: the tests run only if the install worked.
- **Stop on failure.** `set -e` stops a script at the first failing command. Careful: grep that finds nothing "fails".

#### [day1#short-scripts] A short script is the commands you typed, in a file, in order

*From commands to a file*

```bash
# file: counts.sh
#!/usr/bin/env bash
# Five questions over the branch loan logs. Run it from loan-logs: bash counts.sh
set -uo pipefail
logs=data/raw

echo "1. Loans in October"
grep -c '|LOAN|' "$logs/loans-2026-10.log"

echo "2. Loans per month"
grep -h '|LOAN|' "$logs"/*.log | cut -c1-7 | sort | uniq -c
```

> **Habits.** A comment that says how to run it; a variable for the folder; quotes around every variable.

#### [day1#checkpoint-2] Why are there so many rows?

*Checkpoint*

**Question:** The circulation officer runs `grep '|LOAN|' loans-2026-10.log | cut -d'|' -f2 | uniq -c` to count loans per branch, and gets 178 rows for six branches. What is wrong?

- A. uniq only counts neighbouring equal lines; the branches need sorting first
- B. Some branch codes are in lower case
- C. cut picked the wrong field; it should be -f3
- D. The header row is counted as a branch

#### [day1#lab-1-2] One pipeline per question

Lab 1.2 · 25 min

Count loans per branch and month from raw logs, one pipeline per question, and save the five pipelines as a script whose outputs match the reference counts.

[D1_2_loan_pipelines.html](https://sdaiaacademy.github.io/fn-102/labs/D1_2_loan_pipelines.html)

- [ ] Look at the logs with head, wc and grep (4 min)
- [ ] Question 1: loans in October (3 min)
- [ ] Question 2: loans per month (5 min)
- [ ] Question 3: loans per month and branch, with lower-case codes handled (5 min)
- [ ] Questions 4 and 5: the busiest branch-month, and malformed lines (5 min)
- [ ] Save the five as counts.sh and check its exit code (3 min)
- [ ] ✱ Stretch: Make counts.sh exit with 1 when any log holds a malformed line

### Session 3: First commits

#### [day1#s3] First commits

*Session 3*

- Explain what the working tree, the staging area and a commit each hold
- Write an ignore file for outputs, caches, dumps and secrets
- Make small commits with messages that say why

#### [day1#no-history-today] Without version control, the history is in the file names

*How the report is kept today*

```bash
# file: the analyst's shared folder
report.py
report_old.py
report_final.py
report_final_v2_checked.py
report_DONT_USE.py
```

- Which one produced September's numbers?
- What changed between two of them, and why?
- Who changed it, and can it be undone?
- Version control answers all three, for every file, for ever

#### [day1#three-places] A change moves through three places: the working tree, the staging area, a commit

*What git add and git commit do*

1. **Working tree** the files you edit
2. **Staging area** `git add` picks what goes into the next commit
3. **Commit** `git commit` records a snapshot for good

- **git status.** Where every changed file is right now.
- **git diff, git diff --staged.** What changed, before and after `add`.

#### [day1#commit-records] A commit is a snapshot with an author, a date, a message and a parent

*What a commit records*

```bash
# file: terminal
$ git log -1 --format=fuller 9d95dd6
commit 9d95dd6...
Author:     Report Analyst <analyst@sanabel.example>
AuthorDate: Thu Sep 10 2026 +0300   (time cut)
    Add the monthly loans report
```

- **The id.** A hash of everything in it: change one byte, get a new id.
- **The parent.** The commit before; the chain of parents is the history.
- **For ever.** Whatever is in a commit stays in history, even after you delete the file.

#### [day1#ignore-file] Write .gitignore before the first git add

*What never goes in*

```bash
# file: .gitignore
# outputs: rebuilt by the report
output/
# borrower records: personal data
exports/
# secrets
.env
# Python caches and environments
__pycache__/
.venv/
```

- **Ignore what is rebuilt or private.** Outputs, caches, environments, secrets, personal data.
- **Ignoring is not untracking.** A file already committed stays tracked: `git rm --cached`.
- **Prove it.** `git check-ignore -v .env` names the line that ignores it.

#### [day1#key-before-first-commit] A key moves out of the settings before the first commit, not after

*Before anything is committed*

```ini
# file: before: config/settings.ini
[catalogue]
api_url = https://catalogue.sanabel.example/api/v2
api_key = SNBL-7Hq2Vx9...
```

```bash
# file: after: .env (ignored) and .env.example (committed)
# .env
SANABEL_API_KEY=SNBL-7Hq2Vx9...
# .env.example
SANABEL_API_KEY=
```

> **Why now.** Once a key is in a commit, deleting the line later leaves it in history. Day 2 shows what it costs to get it out.

#### [day1#small-commits-messages] One idea per commit, with a subject that says what and why

*Commits a reviewer can read*

| Instead of | Write |
| --- | --- |
| `update` | `Ignore outputs, exports, caches and the .env file` |
| `fix` | `Read the data folder from the project, not a drive` |
| `changes from friday` (40 files) | five commits, one per idea |

- The imperative, as a command to the code: "Add", "Ignore", "Keep"
- Small commits make `revert` precise in session 4

#### [day1#daily-git-loop] Status, diff, add, commit, log: five commands carry most days

*The loop you repeat all week*

```bash
# file: terminal
git status                   # what changed, where it is
git diff                     # the changes not yet staged
git add loans/metrics.py     # stage one file
git commit -m "Say what counts as overdue"
git log --oneline -n 5       # the last five commits
```

> **Read before you add.** `git add .` without `git status` first is how outputs and keys get committed.

#### [day1#checkpoint-3] The analyst adds output/ to .gitignore

*Checkpoint*

**Question:** Yesterday the analyst committed `output/report-2026-10.csv`. Today he adds `output/` to `.gitignore` and commits. What happens to that file?

- A. It is deleted from the folder
- B. It disappears from every commit
- C. It stops being tracked from now on
- D. It stays tracked until he runs `git rm --cached`

#### [day1#lab-1-3] Five small commits

Lab 1.3 · 25 min

Put the library project under version control with an ignore file and five small commits, moving the access key into an ignored file before the first commit.

[D1_3_first_commits.html](https://sdaiaacademy.github.io/fn-102/labs/D1_3_first_commits.html)

- [ ] git init, and a first look with git status (3 min)
- [ ] Write .gitignore for outputs, exports, caches and .env (6 min)
- [ ] Move the key from settings.ini into .env (4 min)
- [ ] Five small commits with clear messages (9 min)
- [ ] Check that nothing ignored is tracked (3 min)
- [ ] ✱ Stretch: Use git add -p to split the changes of one file into two commits

### Session 4: Reading and undoing history

#### [day1#s4] Reading and undoing history

*Session 4*

- Read a history graph and name what each commit changed
- Find the commit that removed a function and restore it
- Undo a pushed commit with revert instead of reset

#### [day1#history-graph] The history is a chain of commits you can read top to bottom

*The repository of Lab 1.4, at start/1.4*

```bash
# file: git log --oneline --graph
* c755138 Note the monthly schedule in the README
* b99f2d3 Simplify the renewal rate
* f593423 Add a Markdown format to the report
* 0b35a88 Tidy the metrics module
* cb1c5ae Say where the monthly logs come from
* eeedb4f Add a README with the run command
* 6615601 Add three months of synthetic loan logs
* 92c3145 Read the catalogue key from the environment
* 8b36430 Ignore outputs, exports, caches and the .env file
* 9d95dd6 Add the monthly loans report
```

#### [day1#finding-a-change] Five commands find the commit behind a line

*Questions the history answers*

| Question | Command |
| --- | --- |
| Which commits touched this file? | `git log --oneline -- loans/metrics.py` |
| Which commit added or removed this text? | `git log -S'def loans_per_member'` |
| Which commit message mentions it? | `git log --grep='renewal'` |
| Who last changed each line? | `git blame loans/metrics.py` |
| What exactly did a commit change? | `git show 0b35a88` |

#### [day1#old-versions] Any file at any commit is one command away

*Getting an old version back*

```bash
# file: terminal
# read it
git show 0b35a88^:loans/metrics.py

# put the whole file back as it was
git restore --source=0b35a88^ loans/metrics.py

# compare two commits
git diff 0b35a88^ 0b35a88 -- loans/report.py
```

- **`0b35a88^`.** The parent: the commit just before.
- **Whole file or one function.** Restoring the whole file also undoes the docstrings the tidy commit added. Copy the function instead.

#### [day1#undo-table] Choose the undo by where the mistake is

*The right undo for each mistake*

| The mistake is | Undo with | Rewrites history? |
| --- | --- | --- |
| in a file you have not added | `git restore <file>` | no |
| staged, not committed | `git restore --staged <file>` | no |
| in your last commit, not pushed | `git commit --amend` | yes, your own only |
| in a commit others already have | `git revert <commit>` | no: a new commit undoes it |
| in local commits you want gone | `git reset --hard <commit>` | yes: never on a shared branch |

#### [day1#revert-not-reset] Revert adds a commit; reset moves the branch back and leaves others behind

*Undoing shared history*

- **git revert b99f2d3.** A new commit, 'Revert "Simplify the renewal rate"', applies the opposite change. Everyone pulls it like any other commit. The mistake and its fix both stay readable.
- **git reset --hard 0b35a88.** The branch forgets the last three commits on your laptop. The membership officer still has them; his next push brings them back or is refused.

> **Rule.** Once a commit is pushed, undo it with a new commit.

#### [day1#renewal-rate-measured] The "simplified" renewal rate divided by every event, not by loans

*BR01, October 2026, from the lab run*

- **9.5%** after b99f2d3: 33 renewals over 348 events
- **21.2%** after the revert: 33 renewals over 156 loans

A plausible number is the dangerous kind of wrong: nobody would have noticed 9.5% without the head of branch services remembering last month. Day 3 adds tests so that the next one is caught by a machine.

#### [day1#checkpoint-4] The bad commit is already on the shared branch

*Checkpoint*

**Question:** The membership officer and the systems administrator have pulled `main`, which includes the analyst's bad commit `b99f2d3` and a later commit on top of it. How should the analyst undo the bad commit?

- A. git reset --hard to the commit before it, then push
- B. git commit --amend
- C. git revert b99f2d3, then push the new commit
- D. git restore loans/metrics.py

#### [day1#lab-1-4] Recover and revert

Lab 1.4 · 25 min

Recover a deleted function and revert a bad commit on a supplied repository, keeping every existing commit. AI off for the first attempt.

[D1_4_recover_revert.html](https://sdaiaacademy.github.io/fn-102/labs/D1_4_recover_revert.html)

- [ ] Read the graph with git log --oneline --graph (4 min)
- [ ] Find the commit that deleted loans_per_member (5 min)
- [ ] Restore the function from the commit before it (6 min)
- [ ] Find the renewal-rate commit and revert it (6 min)
- [ ] Check: the report is right and no commit was lost (4 min)
- [ ] ✱ Stretch: Write one line on why git reset --hard would be wrong here once the branch is shared

#### [day1#wrap-up] Three things from today

*Day 1 · What to keep*

- **Relative to the project.** Paths in a project are relative to it; what differs per machine comes from the environment.
- **Small tools, joined.** Look at the data, then build one pipeline a command at a time. Exit codes say whether it worked.
- **Commits are for ever.** Ignore first, keys out first, small commits; undo shared work with revert.

#### [day1#next] Tomorrow you work with other people's changes

*Before Day 2*

- If the cohort uses a Git host: create your account and add your SSH public key
- Read Pro Git, chapter 3.1, "Branches in a Nutshell"
- Run `uv run lab.py list`: tomorrow starts from `start/2.1`, whatever you finished today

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

## Day 3: Test, automate, report

Tests, a pipeline on every push, a README of measured results and a reproduction

#### [day3#title] Test, automate, report

*SDAIA Academy · Command Line, Git and Reproducible Projects*

Day 3: Tests, a pipeline on every push, a README of measured results and a reproduction

Data & AI Foundations Track · 3 teaching days + capstone day · 4 sessions · 4 labs · FN-102

#### [day3#agenda] Test, automate, report

*Today*

- **Session 1 · Tests for calculations**: Unit tests for the rate functions with small synthetic records, including the empty month that crashes the report
- **Session 2 · Continuous integration**: A pipeline that installs from the lock file and runs the tests on every push, green on main and red on a defect
- **Session 3 · A README that reports results**: Rebuild steps a stranger can follow, a results table produced by one command, a change log and a tagged release
- **Session 4 · Reproduction from a README**: Following a README literally on a clean workspace, and filing issues another person can act on; the capstone brief

#### [day3#review-day2] The lock and pyproject.toml disagree

*Review of Day 2*

**Question:** The systems administrator added a package to `pyproject.toml`, committed, and forgot `uv lock`. The analyst runs `uv sync --locked` on a fresh clone. What happens?

- A. uv updates the lock and installs the new package
- B. uv installs the old lock and ignores the new package
- C. uv stops with an error: the lock needs to be updated
- D. uv falls back to requirements.txt

### Session 1: Tests for calculations

#### [day3#s1] Tests for calculations

*Session 1*

- Write unit tests that state an expected value
- Build small synthetic test data by hand
- Turn an edge case into a failing test before fixing it

#### [day3#why-tests] A test states one expected value, so a machine notices when it changes

*What Day 1's bug would have needed*

```python
# file: tests/test_metrics.py
def test_renewal_rate_is_renewals_per_loan():
    events = [ev("LOAN", item=f"IT-{i}") for i in range(4)] + [ev("RENEW")]
    assert metrics.renewal_rate(events, "BR01") == 0.25
```

- **On commit b99f2d3.** Renewals over all events: 1 of 5, so 0.2. The test fails.
- **After the revert.** 1 renewal over 4 loans: 0.25. The test passes.

#### [day3#small-synthetic-data] Build each test's records by hand, a handful at a time

*Test data you can check by eye*

```python
# file: tests/test_metrics.py
def ev(kind, day="2026-10-05", due="2026-10-26", branch="BR01", member="M-1", item="IT-1"):
    return Event(date.fromisoformat(day), branch, kind, item, member, date.fromisoformat(due))

def test_overdue_rate_counts_returns_after_the_due_date():
    events = [ev("RETURN", day="2026-10-20"), ev("RETURN", day="2026-10-28", item="IT-2")]
    assert metrics.overdue_rate(events, "BR01") == 0.5
```

- **Fast.** The 9 cases run in a few hundredths of a second.
- **Obvious.** One late of two: 0.5, no calculator needed.
- **Safe.** No real member, no file to keep private.

#### [day3#edge-cases] Test the edges: empty, one, the boundary, and the impossible

*Where calculations break*

| Edge | In the loans report | Expected |
| --- | --- | --- |
| Empty | BR05 in September: no events at all | no rate: None, shown as n/a |
| The boundary | a return on the due day | on time, not overdue |
| One | one loan, one member | 1.00 loans per member |
| Impossible | a renewal with no loan that month | a rate above 100%: decide and test it |

#### [day3#empty-month-crash] A branch with no loans stops the whole report

*The September report, before Lab 3.1*

```bash
# file: terminal
$ bash scripts/run_report.sh 2026-09
  File "loans/metrics.py", in renewal_rate
    return renewals / lent
ZeroDivisionError: division by zero
```

1. **1 · A failing test** `renewal_rate([], "BR05") is None`
2. **2 · The fix** return None when nothing was lent
3. **3 · Green** September runs; BR05 shows n/a

#### [day3#parametrize] parametrize runs the same test over a table of inputs and answers

*One test, several cases*

```python
# file: tests/test_metrics.py
@pytest.mark.parametrize("lent, borrowers, expected", [(4, 2, 2.0), (3, 3, 1.0), (5, 2, 2.5)])
def test_loans_per_member(lent, borrowers, expected):
    events = [ev("LOAN", item=f"IT-{i}", member=f"M-{i % borrowers}") for i in range(lent)]
    assert metrics.loans_per_member(events, "BR01") == expected
```

pytest reports each row as its own case: `test_loans_per_member[4-2-2.0]`. A failing row names itself.

#### [day3#running-pytest] The exit code is the verdict; the summary line says why

*Reading pytest's answer*

| You see | Exit code | Means |
| --- | --- | --- |
| `9 passed` | 0 | every case passed |
| `2 failed, 7 passed` | 1 | read each FAILED line: test name and error |
| `no tests ran` | 5 | nothing was collected: wrong folder or file name |

```bash
# file: terminal
uv run pytest -q                       # short output
uv run pytest -q -k empty_month        # only tests whose name matches
uv run pytest -x                       # stop at the first failure
```

#### [day3#checkpoint-1] Which test belongs in the unit tests?

*Checkpoint*

**Question:** You want a unit test that would catch the September crash. Which test is best?

- A. Run the report on the October log and check it does not crash
- B. Compare the printed September table with a saved copy
- C. Check that renewal_rate exists in loans.metrics
- D. Call renewal_rate with no events and expect None

#### [day3#lab-3-1] Tests for the rates

Lab 3.1 · 25 min

Write tests for the loan-rate functions on small synthetic records, including an empty month, and fix the crash the empty month exposes.

[D3_1_rate_tests.html](https://sdaiaacademy.github.io/fn-102/labs/D3_1_rate_tests.html)

- [ ] Run pytest and read the empty test file (3 min)
- [ ] Tests for the renewal and overdue rates (7 min)
- [ ] One parametrized test over three cases (5 min)
- [ ] The empty month: a failing test, then the fix (7 min)
- [ ] Run everything and commit (3 min)
- [ ] ✱ Stretch: Add a test that the report's October loan total equals the count of Lab 1.2

### Session 2: Continuous integration

#### [day3#s2] Continuous integration

*Session 2*

- Read a workflow file: trigger, runner, steps
- Write a pipeline that installs from the lock file and runs the tests
- Read a failing run and find the failing test

#### [day3#what-ci-does] On every push, a clean machine installs the project and runs the tests

*What continuous integration is*

1. **Push** or a pull request
2. **Runner** a fresh machine, a fresh clone
3. **Steps** install from the lock; run the tests
4. **Verdict** green or red, on the commit and the request

> **Why a clean machine.** It has only what is committed, so "works on my laptop" stops being a defence.

#### [day3#workflow-file] A workflow names the trigger, the machine and the steps

*The pipeline of Lab 3.2*

```yaml
# file: .github/workflows/tests.yml
name: tests
on:
  push:
  pull_request:
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v10
      - name: Install exactly what the lock file says
        run: uv sync --locked
      - name: Run the tests
        run: uv run pytest
```

#### [day3#ci-installs-from-lock] Install from the lock in CI, or you test a different environment

*The one line that ties Day 2 to Day 3*

- **uv sync.** Relocks if `pyproject.toml` changed: CI tests versions nobody committed, and a stale lock goes unnoticed.
- **uv sync --locked.** Installs exactly the committed lock, or stops: a forgotten `uv lock` turns the pipeline red.

> **The same rule elsewhere.** Poetry: `poetry install` refuses a lock out of sync. pip-tools: `pip-sync requirements.txt`.

#### [day3#local-runner] The local runner does what the hosted one does, from a fresh clone

*Running the pipeline before you push*

```bash
# file: terminal
$ uv run tools/ci_local.py
local run of .github/workflows/tests.yml on HEAD, 4 steps
[1] uses actions/checkout@v7: stood in for by this machine (fresh clone, uv on the path)
[2] uses astral-sh/setup-uv@v10: stood in for by this machine (fresh clone, uv on the path)
[3] run: uv sync --locked
[4] run: uv run pytest
PASS: every step succeeded
```

#### [day3#red-run] A red run names the step, the test and the line

*The membership officer's branch, seeded/overdue-boundary*

```diff
// file: git diff main -- loans/metrics.py
-    return sum(1 for e in returns if e.day > e.due) / len(returns)
+    return sum(1 for e in returns if e.day >= e.due) / len(returns)
```

```bash
# file: the run
[4] run: uv run pytest
FAILED tests/test_metrics.py::test_return_on_the_due_day_is_on_time
FAIL: step 4 exited with 1
```

> **Read before you rerun.** A red run is information. Rerunning until green hides a flaky test or a real bug.

#### [day3#pipeline-on-the-branch] The workflow file is code: a branch older than it has no pipeline

*A surprise of the lab, explained*

1. **The branch starts** before tests.yml exists
2. **Local run** "no workflow file"
3. **git merge main** the pipeline arrives
4. **Run again** red, for the right reason

> **Hosts do the same.** A push runs the workflow file found in the pushed commit, so a branch older than the pipeline gets no run until main is merged into it.

#### [day3#checkpoint-2] Green on the laptop, red in CI

*Checkpoint*

**Question:** The membership officer's tests pass on his laptop but the pipeline, which runs `uv sync --locked` and `uv run pytest`, is red at the install step. What is the most likely cause?

- A. He added a package to pyproject.toml and did not commit an updated uv.lock
- B. The runner is slower than his laptop
- C. The pipeline tested an older commit
- D. One of his tests is flaky

#### [day3#lab-3-2] A pipeline on every push

Lab 3.2 · 25 min

Add a pipeline that installs from the lock file and runs the tests on every push, run it on main and on a seeded defect, and read both results.

[D3_2_ci_pipeline.html](https://sdaiaacademy.github.io/fn-102/labs/D3_2_ci_pipeline.html)

- [ ] Read a workflow file (4 min)
- [ ] Write tests.yml: checkout, uv, sync from the lock, pytest (7 min)
- [ ] Run it with the local runner (4 min)
- [ ] Run it on the seeded defect and read the red run (5 min)
- [ ] Push, and see the run on the hub (5 min)
- [ ] ✱ Stretch: Push to the class host and compare the hosted run with the local one

### Session 3: A README that reports results

#### [day3#s3] A README that reports results

*Session 3*

- Write rebuild steps that start from a clean clone
- Report a result together with the command that produced it
- Record a release in a change log and a tag

#### [day3#readme-reader] A README is for the stranger who has to rebuild your numbers

*What the README is for*

- **What it is.** Two sentences: what the project computes and for whom.
- **How to rebuild it.** From a clean clone, every command in order, with what each prints.
- **What it found.** The results, each with the command that produced it.

> **The analyst's README today:** "Monthly loans per branch. Go to scripts and run run_report.sh with the month."

#### [day3#rebuild-steps] Start from nothing, and write every command you actually ran

*The rebuild section of Lab 3.3*

```markdown
<!-- file: README.md -->
## Rebuild it on a clean machine

You need Git and uv; uv installs Python 3.12 by itself.

    git clone <the repository's address> loans-report
    cd loans-report
    uv sync --locked
    uv run pytest
    uv run python -m loans.report --month 2026-10 --format markdown
```

#### [day3#results-with-command] A result is reported together with the command that produced it

*October 2026, from the README of Lab 3.3*

```markdown
<!-- file: README.md -->
<!-- results: uv run python -m loans.report --month 2026-10 --format markdown -->
| Branch   | Loans   | Renewal rate   | Loans per member   | Overdue rate   | Members   | Returns   |
|----------|---------|----------------|--------------------|----------------|-----------|-----------|
| BR01     | 156     | 21.2%          | 1.97               | 19.5%          | 79        | 159       |
| BR05     | 65      | 7.7%           | 1.55               | 52.1%          | 42        | 73        |
```

Two of the six rows shown. A number without its command cannot be checked; with it, anyone can rerun it and a script can compare.

#### [day3#readme-goes-stale] A README table goes stale the moment the code or the data changes

*What goes wrong*

```bash
# file: terminal
$ uv run tools/check_readme.py
STALE: uv run python -m loans.report --month 2026-10 --format markdown
  line 3 of the README table: | BR01 | 156 | 21.9% ...
  the command prints:          | BR01 | 156 | 21.2% ...
```

- **Check it.** Run the checker before each release, or as a pipeline step.
- **Never retype.** Paste the command's output; a hand-copied table drifts.

#### [day3#changelog] A change log tells the report's readers what changed in each version

*What changed, for people*

```markdown
<!-- file: CHANGELOG.md -->
## [1.0.0]

### Added
- Overdue rate, members and returns columns.
- Tests for every rate, run on every push.

### Fixed
- A month with no loans at a branch no longer
  stops the report (BR05, September 2026).
```

- The commit log is for developers; the change log is for the head of branch services
- Grouped by Added, Fixed, Removed (Keep a Changelog)
- Versions as MAJOR.MINOR.PATCH (Semantic Versioning): a changed column is a major change for whoever reads the CSV

#### [day3#tagged-release] A tag gives one commit a permanent, readable name

*Naming the version you published*

```bash
# file: terminal
git tag -a v1.0.0 -m "Loans report 1.0.0"
git push origin main --tags
git log --oneline --decorate -n 1
git switch --detach v1.0.0     # rebuild exactly what was released
```

> **For the head of branch services.** "The October numbers come from v1.0.0" can be checked by anyone, next year, in one command.

#### [day3#checkpoint-3] Which README line lets a peer check the number?

*Checkpoint*

**Question:** Four versions of the same sentence in a README. Which one lets a peer reproduce the result?

- A. "BR01's overdue rate in October is 19.5%, as checked by the team."
- B. "BR01's overdue rate in October is 19.5% (see the screenshot)."
- C. "BR01's overdue rate in October is 19.5%: uv run python -m loans.report --month 2026-10, at v1.0.0."
- D. "BR01's overdue rate in October is 19.497%."

#### [day3#lab-3-3] Results with their command

Lab 3.3 · 25 min

Write the rebuild steps and a results table produced by one command, check the README against that command, and tag the first release.

[D3_3_results_readme.html](https://sdaiaacademy.github.io/fn-102/labs/D3_3_results_readme.html)

- [ ] Write the rebuild steps from a clean clone (6 min)
- [ ] Produce the results table with one command (5 min)
- [ ] Put the table and its command in the README (5 min)
- [ ] Check the README against the command (4 min)
- [ ] A change log entry and the tag v1.0.0 (5 min)
- [ ] ✱ Stretch: Write under the table the commit id the numbers came from

### Session 4: Reproduction from a README

#### [day3#s4] Reproduction from a README

*Session 4*

- Rebuild a project from its README alone
- Write an issue with the step, the command, the output and the expected result
- Plan the capstone repository against the rubric

#### [day3#reproduction-is-the-test] A README is proven only when someone else rebuilds from it alone

*The last test of a project*

- **A clean workspace.** An empty folder, a clone, nothing from your own setup.
- **Literal steps.** Type what is written, not what you know was meant.
- **An issue per failure.** The author fixes the README, not you, silently.

#### [day3#follow-literally] An expert's quiet workaround hides the defect from the author

*Why literally*

```bash
# file: README of the visits report, step 4
uv run python visits/report.py --month 2026-10
```

```bash
# file: what happens
    from visits.counts import totals
ModuleNotFoundError: No module named 'visits'
```

You may know that `python -m visits.report` works. Use it to go on, and still file the issue: the next reader may not know.

#### [day3#good-issue] Step, command, what happened, what was promised

*An issue the author can act on*

```markdown
<!-- file: issues/01-install.md -->
# uv sync --locked fails: the lock file is out of date

Step: 2, "Install exactly what the lock file says"
Command:   uv sync --locked
What happened:
    error: The lockfile at `uv.lock` needs to be updated, but `--locked` was provided.
What the README says should happen: the packages install from the lock file.
Workaround: uv lock, then uv sync; but then I install versions nobody tested.
```

#### [day3#three-failed-steps] Three of five README steps failed on a clean workspace

*The visits report, from the course's run of Lab 3.4*

| Step | Result | Cause |
| --- | --- | --- |
| 2 · `uv sync --locked` | failed | pyproject.toml gained a package; the lock was not updated |
| 3 · `uv run pytest` | passed | (and, without `--frozen`, silently rewrote `uv.lock`) |
| 4 · `python visits/report.py` | failed | run by path: the package is not importable |
| 5 · compare the table | failed | BR03: 4,611 printed, 5,023 in the README |

#### [day3#checkpoint-4] Step 4 fails, and you know the fix

*Checkpoint*

**Question:** Reproducing the systems administrator's README, step 4 fails with `ModuleNotFoundError`. You know `python -m visits.report` works. What do you do?

- A. Use -m and move on; the step works now
- B. Use -m to go on, and file an issue with the command, the error and the workaround
- C. Edit the README on main yourself
- D. Stop the reproduction: the README is broken

#### [day3#lab-3-4] Rebuild from the README alone

Lab 3.4 · 25 min

Rebuild a supplied project from its README alone on a clean workspace and file an issue for each failed step.

[D3_4_reproduce_readme.html](https://sdaiaacademy.github.io/fn-102/labs/D3_4_reproduce_readme.html)

- [ ] Clone into a clean workspace (3 min)
- [ ] Follow each step literally and log what happens (10 min)
- [ ] File one issue per failed step (8 min)
- [ ] Swap issues with a neighbour and confirm one (4 min)
- [ ] ✱ Stretch: Propose the fix for one issue as a branch with a pull request description

#### [day3#capstone-kickoff] Your own repository that a classmate rebuilds from its README

*Capstone kickoff*

- **Choose one.** Your own small project with synthetic or open data, or the loans report at v1.0.0 plus one new metric.
- **Submit a public repository with.** a lock file; tests in a pipeline, green on main and red on a seeded defect; one merged pull request with answered review; a README of measured results.

> **Public means published.** No key, no personal data, no large output in any commit: `git log --all -p` is read.

#### [day3#capstone-day-plan] Morning: reproduce a peer's repository. Afternoon: a ten-minute defence

*How the capstone day runs*

- **Peer reproduction.** Clone a classmate's link into an empty folder, follow the README, file an issue per failure. One round of fixes, then reproduce again.
- **The defence.** Four minutes on your repository and results, six minutes of live tasks the assessor chooses: an undo, and a conflict to resolve.

> **Tonight.** Make the repository public, push, and send the link; check that a fresh clone passes `uv sync --locked` and `uv run pytest`.

#### [day3#wrap-up] Three things from today

*Day 3 · What to keep*

- **Test the edges.** Small hand-made data; the empty month and the boundary; a test that can fail.
- **Every push, a clean machine.** Install from the lock, run the tests, read the red runs.
- **Numbers with their command.** A README a stranger follows to the same results, checked, tagged and reproduced.

#### [day3#next] Bring a public repository a stranger can rebuild

*Before the capstone day*

- Push your capstone repository and share the link with the trainer
- Clone it into an empty folder and follow your own README, literally
- Rehearse once: undo a commit with revert, merge a branch with a conflict

## Capstone: Capstone: a reproducible repository and its defence

Peer reproduction in the morning, a ten-minute defence with an undo and a conflict in the afternoon

#### [capstone#title] Capstone: a reproducible repository and its defence

*SDAIA Academy · Command Line, Git and Reproducible Projects*

Capstone: Peer reproduction in the morning, a ten-minute defence with an undo and a conflict in the afternoon

Data & AI Foundations Track · 3 teaching days + capstone day · 4 min talk and demo · 6 min Q&A · FN-102

#### [capstone#agenda] How the capstone day runs

*Capstone*

- **Supervised check, AI off**: shell and version-control tasks in a sandboxed terminal, and a history graph to read
- **Peer reproduction**: rebuild a classmate's repository from its README, file issues, one round of fixes, reproduce again
- **Defences**: ten minutes each: four on the repository, six of live tasks the assessor chooses
- **Review and closing**: what the repositories showed, the follow-up task, what next

#### [capstone#assessment] Three parts, and a reproduction that must succeed

*How the course is assessed*

- **Supervised check · 30%.** AI off. Shell and version-control tasks, and a history graph to read.
- **Capstone repository · 50%.** Scored on the rubric of the next slide.
- **Live defence · 20%.** An undo and a conflict, on request, in your own terminal.

> **To pass:** 70% overall, at least 60% on the supervised check, and a peer reproduction that succeeds after at most one round of fixes.

#### [capstone#rubric] The repository rubric

*How the repository is scored*

| Item | Value |
| --- | --- |
| Peer reproduction | 30 |
| History and review | 20 |
| Tests and continuous integration | 25 |
| README with measured results | 25 |

> **Full marks look like:** a stranger's clean clone passes `uv sync --locked` and the tests, and prints the README's table.

#### [capstone#peer-reproduction] Rebuild a classmate's repository from its README alone

*Morning · as in Lab 3.4*

1. **1 · Clone** into an empty folder
2. **2 · Follow** each step literally, and log it
3. **3 · File** one issue per failed step
4. **4 · Reproduce again** after one round of fixes

> **Record the result** in a closing issue: the commit you reproduced, each step, passed or failed.

#### [capstone#defence-format] Four minutes on your repository, six of live tasks

*Afternoon · ten minutes each*

- **Talk · 4 minutes.** The project, the pipeline's last runs, the results table and the command that made it, one review you answered.
- **Live · 6 minutes.** Tasks the assessor chooses, in your terminal. For example: undo the commit before last without rewriting history; merge this branch and keep both changes.

> **Assistants are allowed in the capstone,** but every step of the defence is yours, live, and you explain it as you go.

#### [capstone#running-order] Who reproduces whom, and who defends when

*Running order*

| # | Presenter | Reproduced by |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first defence*

Close the issues you fixed, check the last pipeline run is green, rehearse an undo and a conflict once.

#### [capstone#now-presenting] Talk

*Now defending*

##### Live tasks

#### [capstone#review] What the repositories showed

*Trainer review*

- **Strongest patterns.** What several repositories got right.
- **Common failures.** The README steps that failed most often in reproduction.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **Follow-up task, within two weeks:** close every issue your peer filed, and ask a second person to reproduce your repository from a clean clone; record the result in an issue
- **Your repository stays yours:** keep the pipeline green and the README's table checked
- **Next Academy courses:** AE-204 Software Engineering with Coding Agents, AE-205 Deploying AI Services, AE-203 Building Applications on Language Models, AE-306 Modern Data Engineering, DS-311 Data Quality, Labelling and Pipelines for Analysis; each lists this course among its prerequisites

#### [capstone#thanks] Thank you

*SDAIA Academy*

Command Line, Git and Reproducible Projects

---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.1.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/slides/day1.html"
---

# Command Line, Git and Reproducible Projects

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

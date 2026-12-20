---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.5.0"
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

*The goal*

- **Day 1 · Shell and history.**
- **Day 2 · Collaborate and lock.**
- **Day 3 · Test, automate, report.**

> **Capstone day.** A classmate rebuilds your project; then a ten-minute defence.

#### [day1#what-reproducible-means] Reproducible: another person runs your commands on your data and gets your numbers

*The word of the week*

| What must be the same | Day |
| --- | --- |
| data and paths | 1 |
| code | 1 and 2 |
| environment | 2 |
| commands and checks | 3 |

#### [day1#how-we-work] You type every command; every lab starts from the same saved state

*How this course works*

- **Hands on the keys.** Twelve 25-minute labs in a terminal.
- **Start from start/\<lab>.** `lab.py start 2.3`: the same start for everyone.
- **Check your evidence.** `lab.py check 2.3` lists what is missing.

> **AI policy.** AI off for the supervised check and the first attempt at Labs 1.4 and 2.2. Elsewhere an assistant may explain; you type.

#### [day1#library-network-case] A public library network and its monthly loans report

*One case study all week*

Six branch libraries, BR01 to BR06. Terminals log each loan, renewal and return; one analyst turns the logs into a monthly report.

- **The logs.** August to October 2026: 3,580 events, one per line.
- **The report.** Loans, renewal rate and loans per member, per branch.
- **The folder.** A drive path, no history, a key in a settings file, borrower records beside the code.

#### [day1#case-people] Four roles, four reasons to care about this report

*Who is who*

| Role | What they need |
| --- | --- |
| **Head of branch services** | Numbers she can trust every month |
| **The analyst who built it** | To go on leave without the report stopping |
| **Systems administrator** | Shared code servers he can support |
| **Data protection officer** | No borrower record where it does not belong |

#### [day1#setup-check] Three tools, one workspace, one command to prove each

*Your setup*

```bash
# file: terminal
git --version          # 2.40 or later
bash --version         # Git Bash on Windows
uv --version           # 0.9 or later
git config user.name   # prints your name

git clone https://github.com/SDAIAAcademy/fn-102
cd fn-102
uv run labs/kit/setup.py
cd ../library-labs
uv run lab.py start 1.1
```

- **The workspace.** `library-labs/` beside the course: every lab's starting point and `lab.py`.
- **Same ids everywhere.** `start/1.4` is `4f2ed48` on every laptop.

#### [day1#agenda] Shell and history

*Today*

- **Session 1 · Working in the shell**: Paths, the working folder, permissions and environment variables, on the loans report as it was found
- **Session 2 · Pipelines over text**: Streams, pipes, redirection, filters and exit codes over three months of loan logs
- **Session 3 · First commits**: The working tree, the staging area and commits, with an ignore file that keeps outputs, dumps and keys out
- **Session 4 · Reading and undoing history**: Reading the graph, finding the commit that changed a line, restoring and reverting without rewriting shared history

#### [day1#course-map] The course at a glance

*Command Line, Git and Reproducible Projects*

### Session 1: Working in the shell

#### [day1#s1] Working in the shell

*Session 1*

- Navigate a project tree with absolute and relative paths
- Read a permission error and change a file's permissions
- Set an environment variable for one command and for a session

Course map: Day 1 of 3, session 1 of 4

#### [day1#course-assumes] Three ideas this course takes as known

*Refresher*

- A **test** runs code on a small input and checks the result; `pytest` runs every test
- A **README** is the file at a project's top that says what it is and how to run it
- Personal data is information that identifies a person, alone or combined with other data

More in FN-101.

#### [day1#shell-is-a-conversation] The shell reads a command, runs a program, and prints what it said

*The terminal*

```bash
# file: terminal
$ ls -l data/raw
-rw-r--r-- 1 analyst staff 48250 loans-2026-08.log
-rw-r--r-- 1 analyst staff 61712 loans-2026-09.log
-rw-r--r-- 1 analyst staff 72676 loans-2026-10.log
```

- **ls** is the program, **-l** an option, **data/raw** an argument
- The shell only finds and starts programs
- What you type can be saved, repeated and reviewed; a click cannot

> **Why it matters.** Every step of a reproducible project is a command someone else can run.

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
| `/srv/library/loans-report` | absolute: the same from anywhere, on this machine only |
| `data/raw` | relative to the working folder: where you are (`pwd`) |
| `..` and `.` | the folder above, this folder |
| `~` | your home folder |

#### [day1#working-folder-decides] A relative path in a script is read from where you ran it, not from where the script is

*Where a script runs from*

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

- **r w x.** Read, write, run: for owner, group, others.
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
```

- **In the report.** `report.py` reads `LOANS_DATA_DIR` before the settings file.
- **Good for.** What differs per machine or must stay private: a data folder, a key.

#### [day1#machine-specific-paths] One computer's path in a shared file fails for the next person

*The first leak of the week*

```ini
# file: config/settings.ini
[paths]
# where the branch logs are copied every month
data_dir = D:/LibraryShare/loans/raw
```

- **What it leaks.** The analyst's disk layout, and a report that runs nowhere else.
- **The rule.** Paths are relative to the project. What differs per machine comes from the environment.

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

[Open the lab](https://sdaiaacademy.github.io/fn-102/labs/D1_1_three_faults.html)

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

Course map: Day 1 of 3, session 2 of 4

#### [day1#three-streams] Every program has three streams: one input and two outputs

*What a program reads and writes*

1. **stdin** standard input: the keyboard, a file, another program
2. **the program** `grep`, `sort`, `python`
3. **stdout** standard output: the results
4. **stderr** standard error: the errors, kept apart

> **Why two outputs.** Results go to a file; errors still reach the screen.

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

Programs joined by pipes form a pipeline.

#### [day1#filters-toolkit] Eight small tools answer most questions about a text file

*Text tools*

| Tool | Does |
| --- | --- |
| `head`, `wc -l` | first lines; line count |
| `grep` | matching lines; `-c` counts, `-v` inverts |
| `cut` | fields (`-d'\|' -f2`) or characters (`-c1-7`) |
| `tr` | replace characters: `tr 'a-z' 'A-Z'` |
| `sort`, `uniq -c` | order; count equal neighbours |
| `awk -F'\|'` | fields and conditions: `'NF != 6'` |

#### [day1#read-the-data-first] Raw logs always hold lines that are not data

*Look before you count*

```bash
# file: data/raw/loans-2026-08.log
date|branch|event|item|member|due
2026-08-01|BR01|LOAN|IT-000058|M-10193|2026-08-22
2026-08-02|br04|LOAN|IT-000402|M-10016|2026-08-23
# terminal BR02 restarted, buffer flushed
2026-08-10|BR01|RETURN|IT-000125|M-10457|2026-08-22|late fee waived
```

- **A header.** At the top of every file.
- **br04.** An old terminal wrote lower case: 134 lines in August.
- **Bad lines.** Comments, a seventh field, a truncated line.

#### [day1#exit-codes] Every command ends with a number, its exit code: 0 means success

*How a program says it worked*

```bash
# file: terminal
$ grep -c '|LOAN|' data/raw/loans-2026-10.log
640
$ echo $?
0
```

```bash
# file: terminal
$ grep -c '|LOST|' data/raw/loans-2026-10.log
0
$ echo $?
1
```

- **Chain on success.** `uv sync && uv run pytest`: tests run only if the install worked.
- **Stop on failure.** `set -e` stops a script at the first failure. Careful: grep that finds nothing "fails".

#### [day1#short-scripts] A short script is the commands you typed, in a file, in order

*From commands to a file*

```bash
# file: counts.sh
#!/usr/bin/env bash
# Five questions over the loan logs. Run from loan-logs: bash counts.sh
set -uo pipefail
logs=data/raw

echo "1. Loans in October"
grep -c '|LOAN|' "$logs/loans-2026-10.log"

echo "2. Loans per month"
grep -h '|LOAN|' "$logs"/*.log | cut -c1-7 | sort | uniq -c
```

> **Habits.** A comment on how to run it; a variable for the folder; quoted variables.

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

[Open the lab](https://sdaiaacademy.github.io/fn-102/labs/D1_2_loan_pipelines.html)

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

Course map: Day 1 of 3, session 3 of 4

#### [day1#no-history-today] Today the report's history is in its file names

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

Version control answers all three. Git keeps every version in a repository: the project folder plus its history.

#### [day1#three-places] A change moves through three places before it is saved for good

*Where a change waits*

1. **Working tree** the files you edit
2. **Staging area** `git add` picks what goes in next
3. **Commit** `git commit` records a snapshot for good

- **git status.** Where every changed file is right now.
- **git diff, git diff --staged.** What changed, before and after `add`.

#### [day1#commit-records] A commit is a snapshot with an author, a date, a message and a parent

*What a commit records*

```bash
# file: terminal
$ git log -1 --format=fuller 8842383
commit 8842383...
Author:     Report Analyst <analyst@library.example>
AuthorDate: Thu Sep 10 2026 +0300   (time cut)
    Add the monthly loans report
```

- **The id.** Computed from the contents: one changed byte, a new id.
- **The parent.** The commit before; the chain of parents is the history.
- **For ever.** What is committed stays in history, even after you delete the file.

#### [day1#ignore-file] Write .gitignore before the first git add

*What never goes in*

```bash
# file: .gitignore
# outputs: rebuilt by the report
output/
# borrower records: personal data
exports/
# keys
.env
# Python caches and environments
__pycache__/
.venv/
```

- **Ignore what is rebuilt or private.** Outputs, caches, keys and passwords, personal data.
- **Ignoring is not untracking.** A committed file stays tracked (Git keeps recording it) until `git rm --cached`.
- **Prove it.** `git check-ignore -v .env` names the line that ignores it.

#### [day1#key-before-first-commit] A key moves out of the settings before the first commit, not after

*Before anything is committed*

```ini
# file: before: config/settings.ini
[catalogue]
api_url = https://catalogue.library.example/api/v2
api_key = CTLG-7Hq2Vx9...
```

```bash
# file: after: .env (ignored) and .env.example (committed)
# .env
CATALOGUE_API_KEY=CTLG-7Hq2Vx9...
# .env.example
CATALOGUE_API_KEY=
```

> **Why now.** Deleting the line later leaves the key in history.

#### [day1#small-commits-messages] One idea per commit, with a subject that says what and why

*Commits a reviewer can read*

| Instead of | Write |
| --- | --- |
| `update` | `Ignore outputs, exports, caches and the .env file` |
| `fix` | `Read the data folder from the project, not a drive` |
| `changes from friday` (40 files) | five commits, one per idea |

- Imperative: "Add", "Ignore", "Keep"
- Small commits can be undone one idea at a time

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

> **Read before you add.** A blind `git add .` is how outputs and keys get committed.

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

[Open the lab](https://sdaiaacademy.github.io/fn-102/labs/D1_3_first_commits.html)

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

Course map: Day 1 of 3, session 4 of 4

#### [day1#history-graph] The history is a chain of commits you can read top to bottom

*Reading the history*

```bash
# file: git log --oneline --graph
* 4f2ed48 Note the monthly schedule in the README
* ce47da9 Simplify the renewal rate
* 2564710 Add a Markdown format to the report
* 9cf934f Tidy the metrics module
* a1a60bd Say where the monthly logs come from
* 02df845 Add a README with the run command
* c8d16cc Add three months of synthetic loan logs
* a3875cb Read the catalogue key from the environment
* 28afd61 Ignore outputs, exports, caches and the .env file
* 8842383 Add the monthly loans report
```

#### [day1#finding-a-change] Five commands find the commit behind a line

*Questions the history answers*

| Question | Command |
| --- | --- |
| Which commits touched this file? | `git log --oneline -- loans/metrics.py` |
| Which commit added or removed this text? | `git log -S'def loans_per_member'` |
| Which commit message mentions it? | `git log --grep='renewal'` |
| Who last changed each line? | `git blame loans/metrics.py` |
| What exactly did a commit change? | `git show 9cf934f` |

#### [day1#old-versions] Any file at any commit is one command away

*Getting an old version back*

```bash
# file: terminal
# read it
git show 9cf934f^:loans/metrics.py

# the whole file, as it was
git restore --source=9cf934f^ loans/metrics.py

# compare two commits
git diff 9cf934f^ 9cf934f -- loans/report.py
```

- **`9cf934f^`.** The parent: the commit just before.
- **Whole file or one function.** Restoring the whole file also undoes the tidy commit's docstrings. Copy the function instead.

#### [day1#undo-table] Choose the undo by where the mistake is

*The right undo for each mistake*

You push commits to a shared copy; colleagues pull them into theirs.

| The mistake is | Undo with | Rewrites history? |
| --- | --- | --- |
| in a file you have not added | `git restore <file>` | no |
| staged, not committed | `git restore --staged <file>` | no |
| in your last commit, not pushed | `git commit --amend` | yes, your own only |
| in a commit others already have | `git revert <commit>` | no: a new commit undoes it |
| in local commits you want gone | `git reset --hard <commit>` | yes: never on shared commits |

#### [day1#revert-not-reset] A revert adds an undoing commit; a reset moves history back and leaves others behind

*Undoing shared history*

- **git revert ce47da9.** A new commit applies the opposite change. Everyone pulls it; the mistake and its fix stay readable.
- **git reset --hard 9cf934f.** Your copy forgets three commits. Colleagues still have them; their next push brings them back or is refused.

> **Rule.** Once a commit is pushed, undo it with a new commit.

#### [day1#renewal-rate-measured] Why did BR01's October renewal rate fall to 9.5%?

*Checking a surprising number*

- **9.5%** after ce47da9
- **21.2%** after the revert

The "simplified" rate divided 33 renewals by all 348 events, not by 156 loans. A plausible number is the dangerous kind of wrong; Day 3's tests catch the next one.

#### [day1#checkpoint-4] The bad commit is already shared

*Checkpoint*

**Question:** Two colleagues have pulled the shared history, `main`, which holds the bad commit `ce47da9` and a later commit on top. How should the analyst undo the bad commit?

- A. git reset --hard to the commit before it, then push
- B. git commit --amend
- C. git revert ce47da9, then push the new commit
- D. git restore loans/metrics.py

#### [day1#lab-1-4] Recover and revert

Lab 1.4 · 25 min

Recover a deleted function and revert a bad commit on a supplied repository, keeping every existing commit. AI off for the first attempt.

[Open the lab](https://sdaiaacademy.github.io/fn-102/labs/D1_4_recover_revert.html)

- [ ] Read the graph with git log --oneline --graph (4 min)
- [ ] Find the commit that deleted loans_per_member (5 min)
- [ ] Restore the function from the commit before it (6 min)
- [ ] Find the renewal-rate commit and revert it (6 min)
- [ ] Check: the report is right and no commit was lost (4 min)
- [ ] ✱ Stretch: Write one line on why git reset --hard would be wrong here once the branch is shared

#### [day1#wrap-up] Three things from today

*Day 1 · What to keep*

- **Relative to the project.** Paths relative to the project; what differs per machine from the environment.
- **Small tools, joined.** Look at the data; build a pipeline one command at a time; read the exit code.
- **Commits are for ever.** Ignore first, keys out first, small commits; undo shared work with revert.

#### [day1#next] Tomorrow you work with other people's changes

*Before Day 2*

- If the cohort uses a shared Git server: create your account, make a key pair with `ssh-keygen -t ed25519` and add its public half (`.pub`)
- Read Pro Git, chapter 3.1, "Branches in a Nutshell"
- Run `uv run lab.py list`: tomorrow starts from `start/2.1`, whatever you finished today

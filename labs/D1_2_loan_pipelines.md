---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.7.1"
lab: "1.2"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D1_2_loan_pipelines.html"
---

# Lab 1.2 · One pipeline per question

Count loans per branch and month from raw logs, one pipeline per question, and save the five pipelines as a script whose outputs match the reference counts.

Day 1 · Session 2: Pipelines over text

### Goal

Answer five questions the head of branch services asks every month from the raw branch logs, each with one pipeline of small commands and no program, and save the five as a script whose outputs match the reference counts.

## What you need

- The workspace; this lab starts from the saved state `start/1.2`: three months of logs in `data/raw`
- `grep`, `cut`, `sort`, `uniq`, `tr`, `wc`, `awk` (all in Git Bash)
- AI policy: tutor. Ask what a flag does; build the pipelines yourself

### Look at the logs with head, wc and grep 4 min

```bash
# file: terminal
uv run lab.py start 1.2
cd 1.2/loan-logs
head -n 5 data/raw/loans-2026-10.log
wc -l data/raw/*.log
grep -v '^20' data/raw/*.log | head
```

One event per line: `date|branch|event|item|member|due`. The last command shows the lines that do not start with a date. What are they?

### Question 1: loans in October 3 min

```bash
# file: terminal
grep -c '|LOAN|' data/raw/loans-2026-10.log
```

Why `'|LOAN|'` with the bars, and why in single quotes?

### Question 2: loans per month 5 min

Build it one command at a time and look at the output after each `|`:

```bash
# file: terminal
grep -h '|LOAN|' data/raw/*.log | head -n 3
grep -h '|LOAN|' data/raw/*.log | cut -c1-7 | head -n 3
grep -h '|LOAN|' data/raw/*.log | cut -c1-7 | sort | uniq -c
```

### Question 3: loans per month and branch, with lower-case codes handled 5 min

Keep the first two fields, cut the day out of the date, then count. Run it once without `tr` and look at BR04.

```bash
# file: terminal
grep -h '|LOAN|' data/raw/*.log | cut -d'|' -f1,2 | cut -c1-7,11- | tr 'a-z' 'A-Z' | sort | uniq -c
```

### Questions 4 and 5: the busiest branch-month, and malformed lines 5 min

Question 4: add `sort -rn | head -n 1` to question 3. Question 5: how many lines are neither the header, nor a comment, nor six fields?

```bash
# file: terminal
grep -h -v -E '^(#|date[|])' data/raw/*.log | awk -F'|' 'NF != 6' | wc -l
```

### Save the five as counts.sh and check its exit code 3 min

Put an `echo` with the question before each pipeline, in a file `counts.sh`, then:

```bash
# file: terminal
bash counts.sh > counts.txt
echo $?
uv run ../../lab.py check 1.2
```

### ✱ Stretch

Make `counts.sh` end with exit code 1 when any log holds a malformed line, so that a monthly job stops before a wrong report goes out. `grep -q` and `exit` are enough.

## Check yourself

1. What does `uniq -c` print if you leave out the `sort` before it, and why?
2. Which question would have been wrong if you had forgotten `tr`?
3. Your script starts with `set -e` and one `grep -c` finds nothing. What happens?

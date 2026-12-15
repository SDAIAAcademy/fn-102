---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.3.0"
lab: "1.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/labs/D1_1_three_faults.html"
---

# Lab 1.1 · Three faults in the project tree

Navigate the report's project tree and fix three seeded faults: a drive path, a read-only output, a script tied to one folder.

Day 1 · Session 1: Working in the shell

### Goal

Make the analyst's monthly loans report run from any folder on any machine, by fixing three faults he never noticed because the report only ever ran on his computer.

## What you need

- The workspace from the setup check (`library-labs`); this lab starts from the saved state `start/1.1`
- A terminal: Bash or Zsh, or Git Bash on Windows
- AI policy: tutor. An assistant may explain an error message; you type the commands

### Start the lab and look around with pwd, ls and cd 4 min

```bash
# file: terminal
uv run lab.py start 1.1
cd 1.1/loans-report
pwd
ls -l
ls config scripts data/raw
cat README.md
```

`pwd` prints the working folder: every relative path you type is read from there. Sketch the tree on paper: which folder holds the code, which the data, which the outputs?

### Run the report as its README says, and read the error 4 min

```bash
# file: terminal
cd scripts
bash run_report.sh 2026-10
```

Read the last line of the error first: it names the file that was not found. Where does that path come from?

### Fault 1: a drive path in the configuration 6 min

```bash
# file: terminal
cd ..
grep -n data_dir config/settings.ini
grep -n LOANS_DATA_DIR loans/report.py
```

The report reads `data_dir` from the settings, unless the environment variable `LOANS_DATA_DIR` is set. Try the variable for one command, then fix the file for good with a path relative to the project:

```bash
# file: terminal
LOANS_DATA_DIR=data/raw uv run --with-requirements requirements.txt python -m loans.report --month 2026-10
nano config/settings.ini        # data_dir = data/raw
```

### Fault 2: a read-only output file 4 min

Run the script again from `scripts`, then come back to the project folder. The data is found now; the next error is about writing. Read the permissions of the file it names:

```bash
# file: terminal
(cd scripts && bash run_report.sh 2026-10)
ls -l output/report-2026-10.csv
chmod u+w output/report-2026-10.csv
ls -l output/report-2026-10.csv
```

The `w` that appears is the permission to write. The analyst's old run left the file read-only.

### Fault 3: a script that runs from one folder only 5 min

```bash
# file: terminal
bash scripts/run_report.sh 2026-10     # from the project folder: it fails
cat scripts/run_report.sh
```

`cd ..` goes up from wherever you are, not from where the script is. Replace it with a line that goes to the project folder from the script's own place:

```bash
# file: scripts/run_report.sh
cd "$(dirname "$0")/.."
```

### Run it from another folder to prove the fixes 2 min

```bash
# file: terminal
cd ..
bash loans-report/scripts/run_report.sh 2026-10
uv run ../lab.py check 1.1
```

### ✱ Stretch

Make the script runnable as `./scripts/run_report.sh`: it already starts with a shebang line; add the executable bit with `chmod +x` and compare `ls -l` before and after. On Linux and macOS it fails with "Permission denied" until you do.

## Check yourself

1. Which of the three faults would a colleague on another computer hit first?
2. Why is `data/raw` in the settings better than the full path of your own copy?
3. When is an environment variable the better place for a setting than a file?

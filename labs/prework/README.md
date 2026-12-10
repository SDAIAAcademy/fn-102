# Pre-work: shell basics and a first look at version control

About five hours of guided self-study before Day 1. It ends with the entry quiz below. You need a
laptop with Git, Bash and uv installed: the setup check is in `labs/README.md`.

## 1. Install (30 minutes)

- Git: https://git-scm.com/install/windows on Windows (it brings Git Bash); the package manager of
  macOS or Linux otherwise.
- uv: https://docs.astral.sh/uv/getting-started/installation/
- Tell Git who you are: `git config --global user.name "Your Name"` and
  `git config --global user.email "you@example.org"`.

## 2. The shell (2 hours)

The Software Carpentry lesson "The Unix Shell", https://swcarpentry.github.io/shell-novice/ ,
episodes 1 to 5: navigating files and directories, working with files, pipes and filters, loops.
Do the exercises in Git Bash on Windows; every command of the lesson works there.

## 3. Version control (2 hours)

- Pro Git, chapter 1.1, "About Version Control":
  https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control
- Pro Git, chapter 2.2, "Recording Changes to the Repository":
  https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository
- The Software Carpentry lesson "Version Control with Git",
  https://swcarpentry.github.io/git-novice/ , episodes 1 to 5.

## 4. Entry quiz (30 minutes, no assistant)

Answer on paper first, then check in a terminal.

1. You are in `/srv/reports/loans`. Which folder does `cd ../..` take you to?
2. What does `ls -l` show that `ls` does not?
3. `grep -c LOAN loans.log` prints `0`. What is its exit code, and why does that matter in a script?
4. What is the difference between `>` and `>>`?
5. What does the pipe `|` connect?
6. After `git add notes.txt`, where is the change: the working tree, the staging area or a commit?
7. `git status` lists `output/report.csv` under "Untracked files". Is it in the repository?
8. Name one thing that should never be committed, and say why.

<details>
<summary>Answers</summary>

1. `/srv`. 2. Permissions, owner, size and date. 3. 1: grep exits with 1 when nothing matched, and
a script with `set -e` stops there. 4. `>` replaces the file, `>>` adds to its end. 5. The output of
the command on its left to the input of the command on its right. 6. The staging area: it goes
into the next commit. 7. No: untracked files are not in any commit. 8. A key or a password (anyone
who can read the history can use it), personal data (the repository may become public), large
outputs (they can be rebuilt and they swell every clone).
</details>

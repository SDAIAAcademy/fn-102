---
course: "Command Line, Git and Reproducible Projects"
code: "FN-102"
version: "2027.2.0"
deck: "capstone"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-102/slides/capstone.html"
---

# Command Line, Git and Reproducible Projects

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
- **Next Academy courses:** AE-204 Software Engineering and Integration for AI Services, AE-205 Deploying AI Services, AE-203 Building Applications on Language Models, AE-306 Modern Data Engineering, DS-311 Data Quality, Labelling and Pipelines for Analysis; each lists this course among its prerequisites

#### [capstone#thanks] Thank you

*SDAIA Academy*

Command Line, Git and Reproducible Projects

# Capstone: a reproducible repository and its defence

Individual. Five hours on the capstone day, prepared from the kickoff at the end of Day 3.

## The task

Choose one:

- **Your own small project**: a script or a small package of your own that computes something
  from data. The data must be synthetic or open; a public repository is publication.
- **The library report plus one metric**: start from the tag `v1.0.0` of the loans report
  (`lab.py start 3.3`, then the reference of Lab 3.3) and add one new metric, for example the
  share of loans renewed twice, or the busiest weekday per branch.

Either way, submit **a public repository link** (GitHub, or the cohort's Forgejo or GitLab) that has:

1. A lock file and a pinned interpreter: `uv sync --locked` installs it on a clean machine.
2. Tests for every calculation, including an empty input, run by a pipeline on every push; the
   last run on the main branch is green, and one run on a seeded defect is red.
3. A history a reviewer can read: small commits, at least one merged pull request with review
   comments answered.
4. A README with the rebuild steps from a clean clone and a results table with the command that
   produced it.
5. No secret, no personal data and no large output in any commit (`git log --all -p` is checked).

## How it is assessed

| Part | Weight |
|---|---|
| Supervised AI-off check: shell and version-control tasks in a sandboxed terminal, and a history graph to read | 30% |
| Capstone repository | 50% |
| Live defence | 20% |

The capstone repository is scored on: peer reproduction 30, history and review 20, tests and
continuous integration 25, README with measured results 25.

Passing: 70% overall, at least 60% on the AI-off check, and a peer reproduction that succeeds
after at most one round of fixes.

## The capstone day

1. **Peer reproduction.** You receive a classmate's repository link. On a clean folder, follow
   their README literally, as in Lab 3.4, and file an issue for every step that fails. The owner
   gets one round of fixes; you then reproduce once more and record the result.
2. **The defence, ten minutes.** Four minutes: walk the assessor through your repository, the
   pipeline and the results. Six minutes: live tasks the assessor chooses, in your terminal, for
   example "undo the commit before last without rewriting history" and "merge this branch and keep
   both changes". You may use an assistant in the capstone, but you perform every step live.

## Follow-up task (tracked, after the course)

Within two weeks: close every issue your peer filed, and ask a second person to reproduce your
repository from a clean clone. Record their result in an issue that you then close.

## Authenticity

The commit and review history is read, the peer reproduction is logged in the issues, and the
commands of the defence are the assessor's choice.

# Changes

## 2027.7.2 (2026-12-24)

No slide, lab, data, outcome or question changed.

- The audience line now opens with "Practitioners", the word the Academy uses for people who do, or are training to do, the hands-on work of a field. It said "Beginners". Who the course is for has not changed.

## 2027.7.1 (2026-12-22)

Source: SDAIA's official texts, read on 22 December 2026. No outcome, lab, data, checkpoint key or practice question changed.

- Corrected: the day 2 notes of `public-repository-is-publication` said that the Data Classification Policy names encryption keys among its Top Secret examples. The example is only the encryption keys used for national infrastructure. The notes now also say why a borrower dump is not Public.

## 2027.7.0 (2026-12-22)

No outcome, lab code, data, checkpoint key or practice question changed.

- Lab 2.1 now says that the September report still stops with an error after the review comments are answered: `renewal_rate` divides by zero for BR05, which was closed that month. Lab 3.1 fixes it.

## 2027.6.0 (2026-12-20)

Source: the Director's decision of 20 Dec 2026: the public text promises only what the course has. No outcome, lab step, data, checkpoint key or practice question changed.

- The supervised AI-off check is removed from the README, the capstone brief, the slides and their notes, Lab 1.4 and the practice page: the course holds no items for it. Its time on the capstone day goes to the peer reproduction.
- Its 30% is shared among the other parts in proportion: the capstone repository counts 70% (was 50%) and the live defence 30% (was 20%). The points inside the repository rubric stay.
- Passing needs 70% overall and a peer reproduction that succeeds after at most one round of fixes. The condition of 60% on the check went with the check.
- AI stays off for the first attempt at Labs 1.4 and 2.2. LO1 is shown by Lab 1.4 and the practice page `labs/practice/history_graph.md`.

## 2027.5.0 (2026-12-20)

Source: check of every figure and statement against the labs and the tools' documentation (20 Dec 2026). No key, outcome, lab step or data changed.

- `ours-theirs-loses-work` and `checkpoint-2` (day 2): in the lab's merge two files conflict, and Git refuses a commit while one of them is unmerged. The slide now takes one side for both files; the checkpoint says that `report.py` is the only file left in conflict.
- `remotes-push-pull` (day 2): the answer to a rejected push is `git pull --no-rebase`, because a Git with no setting stops when both sides have new commits.
- `branch-is-a-pointer` (day 2): the notes no longer say that every repository starts with `main`. `checkpoint-3` (day 2): both `--locked` and `--frozen` refuse to run without a lock file.
- `history-keeps-everything`, `checkpoint-4` (day 2) and Lab 2.4: the key has been in the history since the first commit, which is dated October, not August.
- `read-the-data-first` (day 1): the `br04` line is now a real line of the August log. `exit-codes` (day 1): the notes say which scripts set `-e` and which set `pipefail`.
- `edge-cases` (day 3): a rate above 100% needs more renewals than loans; with no loan there is no rate. `pipeline-on-the-branch` (day 3): the rule is limited to a push; the notes say how GitHub treats an open pull request.
- Lab 2.1, reference pull request: the sentence saying that the September report runs is removed; it runs only after Lab 3.1.
- Practice bank: `fn102-d3-reproduce-points-case` uses the rubric's 30 points for reproduction; `fn102-d1-env-one-command` now says that the settings file's `data_dir` is another folder, which holds every month's log, and uses August. Without that, the second run stops with an error in the project as Lab 1.1 starts it, whose `data_dir` does not exist on the participant's machine, and the September report stops in any case, because one branch (BR05) has no loan in it to divide by.

## 2027.4.0 (2026-12-20)

Source: check of the questions in the trainer notes (20 Dec 2026). Notes only; no slide text, key, lab or data changed.

- `key-before-first-commit` (day 1): the notes no longer ask where the key should go, which the slide before already shows; they ask how the next person will know which variables to set, and press 1 answers with `.env.example`.
- `two-colleagues-same-lines` (day 2): the notes place the pull request in session 1 of the same day. `wrap-up` (day 2): the notes say that the merge with a conflict was today and the undo yesterday.
- `how-we-work` (day 1): the notes say that the AI policy is the course's, not the trainer's choice.

## 2027.3.0 (2026-12-16)

Source: editorial pacing pass across the learning paths (15 Dec 2026): stand alone, introduce before naming, reveal step by step. What the course teaches is unchanged.

- Added: `course-map` (day 1, after the agenda), the generated course map of engine 1.1.0; `course-assumes` (day 1, session 1), a refresher of the three ideas the course takes as known (test, README, personal data); recap callouts on packages in `what-decides-a-run` (day 2) and on modules and `python -m` in `follow-literally` (day 3).
- Terms: 47 terms are introduced with a definition on the slide where each is first needed. They are the course's watch list (`terms` in course.json), so the engine checks every later edit. Headings and kickers that used a term before its slide were reworded (for example `three-places`, `rotate-then-clean`, `what-ci-does`), and the slides before the agenda no longer use later terms (the "Kept by" column of `what-reproducible-means` and the card texts of `three-days-one-report` moved to the notes). "Git branch" is named as such, because the case's branches are libraries; the continuous-integration sense of "pipeline" is introduced with CI on day 3.
- Reveal: 74 slides now show their points step by step; the notes say what each press shows and the question to ask before the answer. Four headings became questions (`renewal-rate-measured`, `what-decides-a-run`, `history-keeps-everything`, `pipeline-on-the-branch`), with the answer on the last press; kickers and header labels of those slides no longer give the answer.
- Kickers name the idea, not the lab step; lab references moved to the notes.
- Notes: pointers to other courses read "depth is in FN-101" (or FN-106); the next-courses list on `what-next` (capstone) is small text.
- Labs: Labs 1.1 to 3.2 say "starts from the saved state start/x.y" instead of "the tag" (tags are taught on day 3, session 3); the stretch of Lab 1.4 says "pulled the commits" instead of "pulled the branch".
- Practice bank: the text of 8 items no longer uses a term before its session (push, host, branch, CI, runner, conflict, rebase, pipeline); ids, option order, keys, outcomes and sessions are unchanged.
- Review fixes: breadcrumbs no longer name a term before its slide (`what-ci-does`, `three-way-merge`, `fast-forward-or-merge-commit`, `rotate-then-clean`); "merge" is defined on `remotes-push-pull`; neutral heading on `overdue-rate-measured`; plain words for the index, "Git object", `main` and the SSH key pair on day 1; the kit README says "saved starting point"; one bank prompt in plainer English.
- Pace: day 1 2,587 words, day 2 2,551, day 3 2,346; no slide was split; every existing slide id is kept.

## 2027.2.0 (2026-12-14)

Source: alignment of the learning paths (14 Dec 2026): pace, gaps, exam-style practice.

- Added: `what-reproducible-means` (day 1, opening): what a reproducible run is, and which day keeps each part of it.
- Added to `remotes-push-pull` (day 2): what to do when a push is rejected (pull, check, push; never force a shared branch).
- Removed: `ssh-keys-preview` (day 1); the key pair is now a step of the `next` slide, with the detail in its notes. `sort-before-uniq` (day 1); its measured 178 rows are in the notes of `checkpoint-2`, which teaches the same trap.
- Pace: Days 1 and 2 cut to the band of the catalog; detail moved to the speaker notes.
- Review: `branch-is-a-pointer` (day 2) shows the reference commits of Lab 2.1, `4bcb551` and `d2f3c42`, which are the same on every laptop, in place of two ids from one solution run that no longer existed after the case rename.
- Practice bank: 16 exam-style items added (scenario, artifact and case items with figures, two "Choose TWO" items); wrong options of 28 older items lengthened with true detail, so that the key is no longer usually the longest option.
- Case: the case organisation is described ("a public library network of six branch libraries", then "the library network") instead of named; the branch names are coded labels ("District D-01 branch" to "District D-06 branch"); the names, hosts, variables and key prefix that carried the old name were renamed (workspace `library-labs`, `CATALOGUE_API_KEY`, `LIBRARY_WS`, `*.library.example`, catalogue keys `CTLG-...`); slide ids `library-network-case` and `case-people`.

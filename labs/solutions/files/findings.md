# Findings: what leaks from this repository

| # | Where | What | Fix |
|---|---|---|---|
| 1 | config/settings.ini, added in "First version", deleted in "Remove the settings file" | the catalogue key SNBL-7H... (still in history) | rotate the key, then remove the file from every commit with git-filter-repo |
| 2 | exports/borrowers_2026-10.csv, added in "Add the borrower export", deleted later | 158 borrower rows with phone numbers (personal data, still in history) | remove from every commit; ask the data protection officer whether it was pushed anywhere |
| 3 | output/loans_all_months.csv | a 2 MB output in the repository | git rm --cached, ignore output/, rebuild it from the report |
| 4 | logs/run-2026-10.log | a run log that lists borrowers and their overdue items | stop logging borrower records; git rm --cached and ignore logs/ |
| 5 | .env | the mailer's SMTP password, in the current tree | rotate the password, git rm --cached .env, ignore .env, commit .env.example |
| 6 | scripts/run_report.sh | cd D:/LibraryShare/loans-report, a path of one machine | cd "$(dirname "$0")/.." |

# Loans report

The monthly loans report of the Sanabel Public Library Network: loans, renewal rate, overdue rate,
loans per member, members and returns for each of the six branches.

## Run it

    bash scripts/run_report.sh 2026-10

It writes `output/report-2026-10.csv` and prints the table. The logs are read from `data/raw`;
set `LOANS_DATA_DIR` to read them from somewhere else.

The logs are copied from the six branch terminals every month by the systems administrator. The copies in
`data/raw` are synthetic.

The report runs on the third working day of each month, after the copies arrive.

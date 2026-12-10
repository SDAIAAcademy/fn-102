# Loans report

The monthly loans report of the Sanabel Public Library Network: loans, renewal rate, overdue rate,
loans per member, members and returns for each of the six branches.

## Run it

You need uv. The first run installs Python 3.12 and the locked packages.

    uv sync --locked
    bash scripts/run_report.sh 2026-10

It writes `output/report-2026-10.csv` and prints the table. The logs are read from `data/raw`;
set `LOANS_DATA_DIR` to read them from somewhere else.

The logs are copied from the six branch terminals every month by the systems administrator. The copies in
`data/raw` are synthetic.

# Visits report

Gate-counter visits per branch for one month, for a public library network of six branch
libraries. The gate counts in `data/` are synthetic. Maintainer: the systems administrator.

## Rebuild it

You need Git and uv.

1. Clone the repository and go into it:

       git clone ../hub/visits-report.git visits-report
       cd visits-report

2. Install exactly what the lock file says:

       uv sync --locked

3. Run the tests:

       uv run pytest

4. Produce the October table:

       uv run python visits/report.py --month 2026-10

5. Compare with the published result. The command must print this table:

| Branch   | Visits   |
|----------|----------|
| BR01     | 5,669    |
| BR02     | 3,577    |
| BR03     | 5,023    |
| BR04     | 2,621    |
| BR05     | 1,703    |
| BR06     | 3,995    |

from pathlib import Path

from visits.counts import totals

SAMPLE = Path(__file__).parent / "sample_counts.csv"


def test_totals_add_up_per_branch():
    assert totals(SAMPLE) == {"BR01": 15, "BR02": 7}

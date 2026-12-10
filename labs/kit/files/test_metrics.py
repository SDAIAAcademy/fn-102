"""Tests for loans.metrics, on small records written by hand."""

from datetime import date

import pytest

from loans import metrics
from loans.load import Event


def ev(kind, day="2026-10-05", due="2026-10-26", branch="BR01", member="M-1", item="IT-1"):
    return Event(date.fromisoformat(day), branch, kind, item, member, date.fromisoformat(due))


def test_loans_counts_only_loans_of_the_branch():
    events = [ev("LOAN"), ev("LOAN", item="IT-2"), ev("RENEW"), ev("LOAN", branch="BR02")]
    assert metrics.loans(events, "BR01") == 2


def test_renewal_rate_is_renewals_per_loan():
    events = [ev("LOAN", item=f"IT-{i}") for i in range(4)] + [ev("RENEW")]
    assert metrics.renewal_rate(events, "BR01") == 0.25


def test_overdue_rate_counts_returns_after_the_due_date():
    events = [ev("RETURN", day="2026-10-20"), ev("RETURN", day="2026-10-28", item="IT-2")]
    assert metrics.overdue_rate(events, "BR01") == 0.5


def test_return_on_the_due_day_is_on_time():
    events = [ev("RETURN", day="2026-10-26", due="2026-10-26")]
    assert metrics.overdue_rate(events, "BR01") == 0.0


@pytest.mark.parametrize("lent, borrowers, expected", [(4, 2, 2.0), (3, 3, 1.0), (5, 2, 2.5)])
def test_loans_per_member(lent, borrowers, expected):
    events = [ev("LOAN", item=f"IT-{i}", member=f"M-{i % borrowers}") for i in range(lent)]
    assert metrics.loans_per_member(events, "BR01") == expected


def test_an_empty_month_has_no_rates():
    assert metrics.loans([], "BR05") == 0
    assert metrics.renewal_rate([], "BR05") is None
    assert metrics.overdue_rate([], "BR05") is None
    assert metrics.loans_per_member([], "BR05") is None


def test_missing_values_print_as_na():
    assert metrics.percent(None) == "n/a"
    assert metrics.two_places(None) == "n/a"
    assert metrics.percent(0.2125) == "21.2%"

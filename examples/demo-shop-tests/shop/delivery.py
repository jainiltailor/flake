"""When an order will arrive."""

from datetime import date, datetime, timedelta, timezone


def dispatch_day():
    """Orders are dispatched the day they are placed, in the warehouse's calendar (UTC)."""
    return datetime.now(timezone.utc).date()


def arrival_date(express=False):
    days = 1 if express else 3
    return dispatch_day() + timedelta(days=days)


def arrives_by_text(express=False):
    return f"Arrives by {arrival_date(express):%A %d %B}"


def is_late(expected, today=None):
    today = today or date.today()
    return today > expected

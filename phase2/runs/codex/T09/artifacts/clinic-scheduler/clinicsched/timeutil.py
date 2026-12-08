"""Time helpers. All stored times are UTC; clinics work in local wall-clock time."""
from __future__ import annotations

from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

UTC = timezone.utc


def as_utc(dt: datetime) -> datetime:
    if dt.tzinfo is None:
        return dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC)


def to_utc(local_naive: datetime, tz: str) -> datetime:
    return local_naive.replace(tzinfo=ZoneInfo(tz)).astimezone(UTC)


def to_local(dt_utc: datetime, tz: str) -> datetime:
    if dt_utc.tzinfo is None:
        dt_utc = dt_utc.replace(tzinfo=UTC)
    return dt_utc.astimezone(ZoneInfo(tz))


def local_date(dt_utc: datetime, tz: str) -> date:
    return to_local(dt_utc, tz).date()


def iso(dt: datetime, *, timespec: str = 'seconds') -> str:
    return as_utc(dt).isoformat(timespec=timespec).replace('+00:00', 'Z')


def parse_iso(s: str) -> datetime:
    return as_utc(datetime.fromisoformat(s.replace('Z', '+00:00')))


def hours_between(a: datetime, b: datetime) -> float:
    return (b - a).total_seconds() / 3600.0


def day_start_local(day: date, tz: str) -> datetime:
    return datetime.combine(day, time(0, 0)).replace(tzinfo=ZoneInfo(tz))


def add_minutes(dt: datetime, minutes: int) -> datetime:
    return dt + timedelta(minutes=minutes)

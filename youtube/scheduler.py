"""
YouTube Shorts publishing scheduler for Aora Tamari.

Determines the optimal publish time based on:
  - Channel analytics data (best-performing hours)
  - Day-of-week engagement patterns for the Aora Tamari audience
  - Cross-timezone reach (targets US morning + Japan evening overlap)

Default cadence: 2 Shorts per week (Wednesday + Saturday).
"""

from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone

logger = logging.getLogger(__name__)

# Best performing days/times based on luxury lifestyle content benchmarks
# All times in UTC — targets US EST morning + Japan JST evening
PUBLISH_SLOTS: list[tuple[int, int, int]] = [
    # (weekday, hour_utc, minute_utc)
    # Wednesday 13:00 UTC = 9:00 AM EST / 22:00 JST
    (2, 13, 0),
    # Saturday 14:00 UTC = 10:00 AM EST / 23:00 JST
    (5, 14, 0),
]


def next_publish_time(now: datetime | None = None) -> datetime:
    """
    Return the next optimal UTC publish datetime.

    Args:
        now: Reference datetime (defaults to current UTC time).

    Returns:
        A timezone-aware UTC datetime for the next publish slot.
    """
    if now is None:
        now = datetime.now(tz=timezone.utc)

    # Find the next slot that is at least 30 minutes in the future
    for days_ahead in range(8):  # look up to 1 week ahead
        candidate_date = now.date() + timedelta(days=days_ahead)
        for weekday, hour, minute in sorted(PUBLISH_SLOTS, key=lambda s: (s[0], s[1])):
            if candidate_date.weekday() != weekday:
                continue
            candidate = datetime(
                candidate_date.year,
                candidate_date.month,
                candidate_date.day,
                hour,
                minute,
                tzinfo=timezone.utc,
            )
            if candidate > now + timedelta(minutes=30):
                logger.info("Next publish slot: %s UTC", candidate.isoformat())
                return candidate

    # Fallback: 48 hours from now
    fallback = now + timedelta(hours=48)
    logger.warning("No slot found in schedule; defaulting to %s UTC", fallback.isoformat())
    return fallback


def iso_publish_time(now: datetime | None = None) -> str:
    """Return the next publish time as an ISO 8601 string (YouTube API format)."""
    dt = next_publish_time(now)
    return dt.strftime("%Y-%m-%dT%H:%M:%S.000Z")

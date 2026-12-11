from __future__ import annotations

from typing import Mapping, Optional

DEFAULT_POLL_INTERVAL_MS = 1000
"""Delay used when the server sends no usable `openai-poll-after-ms` hint."""

MAX_POLL_INTERVAL_MS = 2_147_483_647
"""Largest delay a millisecond timer accepts on every supported runtime."""

POLL_INTERVAL_HEADER = "openai-poll-after-ms"


def parse_poll_interval_ms(headers: Mapping[str, str], *, default_ms: int = DEFAULT_POLL_INTERVAL_MS) -> int:
    """Read the server polling hint, ignoring values a timer cannot take.

    A negative hint makes ``sleep`` return immediately on some anyio versions and
    raises on others, and a hint past the timer range overflows. Both are treated
    as absent so the default delay applies.
    """
    header = headers.get(POLL_INTERVAL_HEADER)
    if header is None:
        return default_ms
    try:
        interval = int(header.strip())
    except (AttributeError, TypeError, ValueError):
        return default_ms
    if 0 <= interval <= MAX_POLL_INTERVAL_MS:
        return interval
    return default_ms

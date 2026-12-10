"""Parse a human duration string into seconds, using the shared grammar."""

from __future__ import annotations

import math
import re
from datetime import timedelta

from ._api import Dialect, parse_ns
from ._errors import DurationError, DurationRangeError
from ._iso import Reference
from ._numbers import check_length, to_timedelta
from ._units import SECONDS_BY_UNIT

_TOKEN = re.compile(r"\s*(\d+(?:\.\d+)?)\s*([a-zA-Z]+)\s*")


def parse(text: str) -> float:
    """Return the seconds described by ``text``.

    >>> parse("28:30:00")
    102600.0
    """
    if not isinstance(text, str):
        raise DurationError("expected text")
    check_length(text)
    cleaned = text.strip()
    if not cleaned:
        raise DurationError("empty duration")
    result = _parse_clock(cleaned) if ":" in cleaned else _parse_tokens(cleaned)
    if not math.isfinite(result):
        raise DurationRangeError("duration is not finite")
    return result


def parse_timedelta(
    text: str, *, dialect: Dialect | None = None, reference: Reference | None = None
) -> timedelta:
    """Return ``text`` as a :class:`datetime.timedelta`.

    Without ``dialect`` this reads the 0.1.0 grammar, like :func:`parse`. With a dialect
    name (see :data:`Dialect`) it parses exactly through integer nanoseconds and raises
    :class:`DurationRangeError` rather than drop a sub-microsecond remainder.

    >>> parse_timedelta("PT1H30M", dialect="iso8601")
    datetime.timedelta(seconds=5400)
    """
    if dialect is not None:
        return to_timedelta(parse_ns(text, dialect=dialect, reference=reference))
    try:
        return timedelta(seconds=parse(text))
    except OverflowError as exc:
        raise DurationError("duration out of range") from exc


def _parse_tokens(text: str) -> float:
    total = 0.0
    seen: set[str] = set()
    position = 0
    for match in _TOKEN.finditer(text):
        if match.start() != position:
            break
        symbol = match.group(2).lower()
        size = SECONDS_BY_UNIT.get(symbol)
        if size is None:
            raise DurationError("unknown unit")
        if symbol in seen:
            raise DurationError("unit repeated")
        seen.add(symbol)
        total += float(match.group(1)) * size
        position = match.end()
    if position != len(text) or not seen:
        raise DurationError("cannot parse duration")
    return total


def _parse_clock(text: str) -> float:
    parts = text.split(":")
    if len(parts) not in (2, 3):
        raise DurationError("cannot parse clock duration")
    *lead, last = parts
    total = 0.0
    for field in lead:
        if not field.isdigit():
            raise DurationError("cannot parse clock duration")
        try:
            total = total * 60 + float(field)
        except ValueError as exc:
            raise DurationError("cannot parse clock duration") from exc
    try:
        seconds = float(last)
    except ValueError as exc:
        raise DurationError("cannot parse clock duration") from exc
    if seconds < 0:
        raise DurationError("negative seconds")
    return total * 60 + seconds

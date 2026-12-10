"""Typed, zero-dependency round-trip between human durations and seconds, one grammar both ways.

Exact parsing to integer nanoseconds and canonical formatting in the Go, ISO 8601,
systemd, Prometheus and human dialects, plus humanizing and search in free text.

>>> from durospan import DIALECTS, Dialect, Style, Unit
>>> dialect: Dialect = "go"
>>> dialect in DIALECTS
True
>>> style: Style = "clock"
>>> unit: Unit = "s"
>>> import durospan
>>> durospan.format(90, style=style)
'00:01:30'
>>> durospan.humanize(1_000_000_000, smallest=unit)
'1s'
>>> durospan.find_durations("wait 2s", dialect=dialect)[0]
DurationMatch(start=5, end=7, text='2s', ns=2000000000)
"""

from __future__ import annotations

from ._api import DIALECTS, Dialect, convert, format_duration, parse_ns, parse_seconds
from ._errors import (
    AmbiguousDurationError,
    DurationError,
    DurationRangeError,
    DurationSyntaxError,
)
from ._find import DurationMatch, find_durations
from ._format import format, format_timedelta
from ._humanize import Unit, humanize
from ._parse import parse, parse_timedelta
from ._style import Style

__version__ = "1.0.0"

__all__ = [
    "DIALECTS",
    "AmbiguousDurationError",
    "Dialect",
    "DurationError",
    "DurationMatch",
    "DurationRangeError",
    "DurationSyntaxError",
    "Style",
    "Unit",
    "convert",
    "find_durations",
    "format",
    "format_duration",
    "format_timedelta",
    "humanize",
    "parse",
    "parse_ns",
    "parse_seconds",
    "parse_timedelta",
]

# durospan

[![Lianes8 Certified](https://lianes8studio.com/certified/lianes8-certified-badge.svg)](https://lianes8studio.com/certified)

Typed, zero-dependency round-trip between human durations and seconds, one grammar both ways.

## Install

```
pip install durospan
```

## Usage

```python
import durospan

# Parse human text into seconds (a float) or a timedelta.
durospan.parse("1d 4h30m")  # 102600.0
durospan.parse("2h30m")  # 9000.0
durospan.parse("90s")  # 90.0
durospan.parse("1.5h")  # 5400.0
durospan.parse("28:30:00")  # 102600.0  (clock input is accepted too)
durospan.parse_timedelta("1h 30m")  # datetime.timedelta(seconds=5400)

# Format seconds (or a timedelta) back, in the same grammar.
durospan.format(102600)  # "1d 4h 30m"   (default token style)
durospan.format(102600, style="compact")  # "1d4h30m"
durospan.format(102600, style="clock")  # "28:30:00"
durospan.format(90.5, style="clock")  # "00:01:30.5"
td = durospan.parse_timedelta("1h 30m")
durospan.format_timedelta(td, style="clock")

# The legacy float interface uses ordinary decimal duration strings.
seconds = 90.5
assert durospan.parse(durospan.format(seconds)) == seconds
```

For exact round trips with up to nine fractional digits, use the integer nanosecond
API below. For very small floats, legacy token and compact output can contain
scientific notation that the parser does not accept. Legacy clock output can lose
precision instead (for example, 1e-10 seconds can parse back as zero).

Bad input raises `durospan.DurationError` (a `ValueError`): unknown units, repeated
units, trailing junk, negatives and non-finite values are all rejected.

## Real formats, exactly

`durospan` also reads and writes the duration formats other tools use, exactly, through
integer nanoseconds:

```python
from datetime import date
import durospan

durospan.parse_ns("1h30m", dialect="go")  # 5400000000000
durospan.parse_ns("-2562047h47m16.854775808s", dialect="go")  # -9223372036854775808
durospan.parse_ns("PT1H30M", dialect="iso8601")  # 5400000000000
durospan.parse_ns("2 h 30 min", dialect="systemd")  # 9000000000000
durospan.parse_ns("1w2d", dialect="prometheus")  # 777600000000000
durospan.parse_ns("1 hour, 30 minutes")  # 5400000000000 (human, the default)
durospan.parse_seconds("300ms", dialect="go")  # Decimal('0.300000000')

durospan.format_duration(5_400_000_000_000, dialect="go")  # '1h30m0s'
durospan.convert("2h45m30.5s", source="go", target="iso8601")  # 'PT2H45M30.5S'

# ISO years and months have no fixed length: give a date or get an error, never a guess.
durospan.parse_ns("P1M", dialect="iso8601", reference=date(2024, 1, 31))  # 29 days

durospan.humanize(3725 * 10**9, precision=2)  # '1h 2m'
durospan.humanize(3725 * 10**9, long=True)  # '1 hour, 2 minutes, 5 seconds'

durospan.find_durations("retry in 5 minutes, give up after 2 h 30 min")
# [DurationMatch(start=9, end=18, text='5 minutes', ns=300000000000), ...]
```

Dialects: `human`, `go` (`time.ParseDuration` and `Duration.String`, bit for bit),
`iso8601`, `systemd` (`systemd.time(7)`) and `prometheus` (`model.ParseDuration`). Errors
are typed (`DurationSyntaxError`, `DurationRangeError`, `AmbiguousDurationError`) and
carry a position when the parser can locate a bad token; `explain()` returns the diagnostic without echoing the input.

## Command line

```
durospan parse 1h30m --dialect go                    # 5400000000000
durospan convert "2 h 30 min" --from systemd --to prometheus   # 2h30m
durospan humanize 5400s --long                       # 1 hour, 30 minutes
durospan find app.log --dialect go
```

See [GUIDE.md](https://github.com/JaviLianes8/durospan/blob/main/GUIDE.md) for every dialect, the exactness rules and the sources the test
vectors come from.

## Why

Python makes you choose one direction or a kitchen sink:

- `pytimeparse` parses `"1h30m"` into seconds but cannot format a number back.
- `humanize` formats a number into prose but cannot parse it back.
- `humanfriendly` parses and formats durations alongside other terminal helpers.
  Durospan focuses on duration conversion between dialects.
- `pydura` does both with nanosecond precision, but it requires Python 3.14+.

`durospan` is the small, focused piece in the middle: one shared unit table drives both
the parser and formatter. The package is fully typed,
`py.typed`, zero-dependency and runs on Python 3.10+. Three output styles cover the common
shapes: `token` (`1d 4h 30m`), `compact` (`1d4h30m`) and `clock` (`HH:MM:SS`), and clock
text is accepted on input as well. The nanosecond API converts between the documented subsets of Go, ISO 8601,
systemd and Prometheus without losing precision when the target can represent the
value. See the [dialect guide](https://github.com/JaviLianes8/durospan/blob/main/GUIDE.md)
for limits and the systemd nanosecond extension.

## License

For release notes, see the [changelog](https://github.com/JaviLianes8/durospan/blob/main/CHANGELOG.md).

MIT. See [LICENSE](https://github.com/JaviLianes8/durospan/blob/main/LICENSE).

## Links

- Website: https://lianes8studio.com
- GitHub: https://github.com/JaviLianes8
- LinkedIn: https://www.linkedin.com/in/jlianes/

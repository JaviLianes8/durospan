"""The error types raised by the duration grammars."""

from __future__ import annotations


class DurationError(ValueError):
    """Raised when a duration string or value does not fit the grammar.

    Every error raised by ``durospan`` is a ``DurationError`` (and so a ``ValueError``).
    When the problem sits at a known place in the input, ``text`` holds the input,
    ``position`` the zero-based index of the offending character and ``token`` the
    offending piece of text; otherwise they are ``None``.
    """

    def __init__(
        self,
        message: str = "",
        *,
        text: str | None = None,
        position: int | None = None,
        token: str | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.text = text
        self.position = position
        self.token = token

    def explain(self) -> str:
        """Return a diagnostic without reproducing the input.

        >>> import durospan
        >>> try:
        ...     durospan.parse_ns("1h 30x")
        ... except durospan.DurationError as exc:
        ...     print(exc.explain())
        unknown unit at position 5
        """
        return self.message


class DurationSyntaxError(DurationError):
    """The text does not follow the dialect's grammar.

    >>> import durospan
    >>> try:
    ...     durospan.parse_ns("1x")
    ... except durospan.DurationSyntaxError as exc:
    ...     print(exc.position)
    1
    """


class DurationRangeError(DurationError):
    """The value cannot be held, or the requested precision would be lost.

    >>> import durospan
    >>> try:
    ...     durospan.format_duration(1, dialect="prometheus")
    ... except durospan.DurationRangeError as exc:
    ...     print(exc)
    Prometheus durations have millisecond precision
    """


class AmbiguousDurationError(DurationError):
    """The text uses years or months, whose length depends on a calendar date.

    Pass ``reference=`` (a ``datetime`` or ``date``) to resolve ISO 8601 years and months
    on the calendar; ``durospan`` never assumes a fixed length for them on its own.

    >>> import durospan
    >>> try:
    ...     durospan.parse_ns("P1M", dialect="iso8601")
    ... except durospan.AmbiguousDurationError as exc:
    ...     print(exc.token)
    1M
    """


def syntax_error(message: str, text: str, position: int, token: str) -> DurationSyntaxError:
    """Build a syntax error whose message names the token and its position."""
    full = f"{message} at position {position}"
    return DurationSyntaxError(full, text=text, position=position, token=token)

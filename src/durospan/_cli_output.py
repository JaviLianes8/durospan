"""Write CLI output without an interpreter shutdown error on a closed pipe."""

from __future__ import annotations

import errno
import os
import stat
import sys


class ClosedOutput(Exception):
    pass


def write_output(text: str) -> None:
    try:
        sys.stdout.write(text)
        sys.stdout.flush()
    except OSError as exc:
        fd = sys.stdout.fileno()
        if not isinstance(exc, BrokenPipeError) and not (
            os.name == "nt" and exc.errno == errno.EINVAL and stat.S_ISFIFO(os.fstat(fd).st_mode)
        ):
            raise
        # Redirect the stream before interpreter shutdown retries a failed buffered flush.
        sink = os.open(os.devnull, os.O_WRONLY)
        try:
            os.dup2(sink, fd)
        finally:
            os.close(sink)
        raise ClosedOutput from None

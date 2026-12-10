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
        broken_pipe = isinstance(exc, BrokenPipeError)
        maybe_windows_pipe = os.name == "nt" and exc.errno == errno.EINVAL
        if not (broken_pipe or maybe_windows_pipe):
            raise
        fd = _output_fd(windows_probe=not broken_pipe)
        if fd is None:
            raise
        # Redirect the stream before interpreter shutdown retries a failed buffered flush.
        sink = os.open(os.devnull, os.O_WRONLY)
        try:
            os.dup2(sink, fd)
        finally:
            os.close(sink)
        raise ClosedOutput from None


def _output_fd(*, windows_probe: bool) -> int | None:
    try:
        fd = sys.stdout.fileno()
        if windows_probe and not stat.S_ISFIFO(os.fstat(fd).st_mode):
            return None
        return fd
    except (OSError, ValueError):
        return None

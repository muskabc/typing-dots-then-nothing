#!/usr/bin/env python3
"""Write the one-line entry for Typing Dots, Then Nothing."""

import os
from pathlib import Path

LINE = (
    "Her typing dots blinked for a full minute, vanished, and I ate both "
    "halves of the sandwich I'd cut diagonally for company."
)


def validated_line() -> str:
    """Guard the contest gate: one non-blank line of 1-140 characters."""
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single non-blank line")
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry is {len(LINE)} characters, outside 1-140")
    return LINE


def main() -> None:
    payload = (validated_line() + "\n").encode("utf-8")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    # Create the file readable (0644) without chmod-ing any scorer-owned
    # path afterwards: relax the umask just for this creation, then restore.
    previous_umask = os.umask(0o022)
    try:
        fd = os.open(
            output_dir / "entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644
        )
    finally:
        os.umask(previous_umask)
    try:
        os.write(fd, payload)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()

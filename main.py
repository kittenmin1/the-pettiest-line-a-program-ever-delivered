#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered - make.fun entry.

The line: a word processor that autocorrects your name to someone
else's, then asks whether you are sure you exist. That is the
pettiest thing software can do to a person: not a crash, not a
data loss, just a quiet little edit that erases who you are and
then doubts you for noticing.

This program's whole job is to deliver that one line to the
harness: it validates the line against the competition gate
(non-empty, not only whitespace, UTF-8, at most 140 characters),
writes it to ``/output/entry.txt`` with no trailing newline,
reads it back, and verifies the file on disk matches the line
exactly. Deterministic, offline, Python standard library only.
"""

import os
import sys

ENTRY_LINE = (
    "My word processor autocorrected my name to someone else's, "
    "then asked if I was sure I existed."
)
MAX_CHARS = 140  # the competition gate: at most 140 characters


def validate_line(line: str) -> None:
    """Check the line against the gate before anything is written."""
    if not line:
        raise ValueError("entry line is empty")
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    line.encode("utf-8")  # raises if the line is not valid UTF-8
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the "
            f"{MAX_CHARS}-character gate"
        )


def output_path() -> str:
    """Return the harness output path, with a local fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return os.path.join("/output", "entry.txt")
    except OSError:
        pass
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate_line(ENTRY_LINE)
    target = output_path()
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY_LINE:
        raise IOError(f"read-back mismatch in {target}")
    # Re-check the file on disk as raw bytes, not just the string in
    # memory: the judge reads bytes, so a trailing newline or an
    # encoding slip in the write must fail here, not at scoring.
    with open(target, "rb") as handle:
        raw = handle.read()
    if raw.endswith(b"\n"):
        raise IOError(f"trailing newline in {target}")
    validate_line(raw.decode("utf-8"))
    print(f"wrote {target} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

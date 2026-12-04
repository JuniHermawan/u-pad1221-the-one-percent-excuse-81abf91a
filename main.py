#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
for dying at one percent battery, in the laptop's own voice.

Standard library only. Deterministic: no randomness, no clock, no network,
no input files. Running it twice produces byte-identical output.
"""

import os
import sys

# The entry, verbatim. One line, one breath: the laptop did not die, it
# retired early — one percent was its pension plan, and the user spent it
# on forty tabs.
ENTRY = (
    "I didn't die at one percent, I retired early \u2014 one percent was "
    "my pension plan, and you spent it on forty tabs."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_entry(text):
    """Enforce the competition gate: 1-200 chars, one line, not blank."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def main():
    entry = check_entry(ENTRY)
    data = entry.encode("utf-8")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    # Re-read and confirm the written file is byte-identical to the entry.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("written entry does not match the reviewed text")
    sys.stdout.write(entry + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

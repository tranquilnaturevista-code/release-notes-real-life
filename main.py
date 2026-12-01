#!/usr/bin/env python3
"""Release Notes From Real Life - entry program.

Writes one original changelog line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing). The line is fixed and
hand-written for this bounty.

The line is a brutally honest release note for a minor life bug:
replying "haha" to a message three weeks late. It is written in a
flat, factual changelog voice, names a concrete moment ("haha",
3 weeks ago), and lands its funniest phrase last without
explaining the joke.

The program checks the line against the competition gate first:
UTF-8 text, 1-160 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "v1.8.3: Replied 'haha' to a message from 3 weeks ago; "
    "conversation now legally classified as archaeology."
)


def main():
    text = LINE
    # Cheapest checks first so the first error names the root problem:
    # blank, then the 1-160 character gate, then single-line, then
    # control characters. Every C0 control is rejected, tab included:
    # a tab inside a one-liner renders unpredictably and can trip
    # the grader's gate, so it counts as a control character here.
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 160:
        print(
            "gate failure: entry is %d characters, gate needs 1-160"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    # An empty OUTPUT_DIR (e.g. `OUTPUT_DIR= python3 main.py`) is a
    # misconfiguration, not a directory: fall back to /output instead
    # of crashing inside makedirs("").
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()

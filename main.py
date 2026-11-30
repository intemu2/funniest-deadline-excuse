"""The Funniest Deadline Excuse — make.fun entry.

Writes a single line (at most 120 characters) to entry.txt.
The line is the funniest excuse a human gives for missing a deadline.
"""

import os
import sys

# The entry: one line, 103 characters, no trailing newline.
EXCUSE = (
    "I finished it at midnight, then my laptop updated, restarted, "
    "and sent you a blank file signed Regards."
)

EXPECTED_CHARS = 103


def check_line(line):
    """Validate a candidate entry line.

    Returns (True, "") when the line is acceptable, otherwise
    (False, reason). Rejects empty lines, lines over 120 characters,
    lines containing a newline, and lines whose byte length is not 103.
    """
    if not line:
        return False, "line is empty"
    if not line.strip():
        return False, "line is only whitespace"
    if "\n" in line or "\r" in line:
        return False, "line contains a newline"
    if len(line) > 120:
        return False, "line is over 120 characters"
    if len(line.encode("utf-8")) != EXPECTED_CHARS:
        return False, "line is not 103 bytes"
    return True, ""


def main():
    ok, reason = check_line(EXCUSE)
    if not ok:
        print(f"invalid entry: {reason}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = EXCUSE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"{len(EXCUSE)} characters written to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

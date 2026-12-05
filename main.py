"""Write one brutal Wi-Fi roast line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only, no network access, fully deterministic.
"""

import os
import sys

LINE = (
    "My Wi-Fi shows full bars, then drops me mid-sentence \u2014 "
    "a bodyguard who faints at the first loud noise and only "
    "feels brave in the kitchen corner."
)


def validate(line):
    """Gate: the entry must be one non-blank line of 1-180 chars."""
    if not line or not line.strip():
        return "entry line is blank"
    if "\n" in line or "\r" in line:
        return "entry line must be a single line"
    if len(line) > 180:
        return "entry line is %d chars, over the 180-char limit" % len(line)
    return None


def main():
    error = validate(LINE)
    if error is not None:
        print("error: " + error, file=sys.stderr)
        raise SystemExit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

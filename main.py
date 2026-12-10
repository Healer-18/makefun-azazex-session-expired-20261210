#!/usr/bin/env python3
"""Entry for make.fun competition
u-azazex-your-session-has-expired-the-one-line-6bbcc24e.

Writes exactly one line (at most 199 characters) to /output/entry.txt:
a funny, stinging rewrite of the "your session has expired, please
log in again" notice. The joke is framed as a break-up: the session
didn't just time out, it moved on -- and so did everything in it.
"""

import os
import stat

# The entry: one line, punchline lands on the final words.
LINE = (
    "Your session expired. Please log in again \u2014 your cart has moved on, "
    "your discounts have forgotten you, and the server has already "
    "started seeing other people."
)


def validate(line: str) -> None:
    """The gate: UTF-8 text of 1 to 199 characters, not only whitespace,
    and exactly one line."""
    assert isinstance(line, str)
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars, must be 1..199"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert "  " not in line, "line must not contain double spaces"
    line.encode("utf-8")  # must be valid UTF-8


def output_path() -> str:
    """Resolve the output path, creating /output if needed.

    The entry is written to a fixed location so the grader can find it
    without knowing anything about this script's working directory.
    """
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    validate(LINE)

    # Punchline placement: the joke builds in three beats (cart, discounts,
    # server) and the sting -- "started seeing other people" -- lands on
    # the final words, so the reader only gets it at the very end.
    out_path = output_path()

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # The grader reads the output as another user: world-readable file.
    os.chmod(out_path, 0o644)

    print(f"wrote {len(LINE)} chars to {out_path}:")
    print(LINE)


if __name__ == "__main__":
    main()

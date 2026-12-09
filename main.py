#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes the funniest thing a phone would say if it could talk, in the
phone's own voice, to /output/entry.txt, enforcing the competition
gate in code.
"""

import os

# Parent pass: entrypoint re-verified locally; entry text kept byte-exact.

LINE = (
    "I know your passwords, your 3 a.m. searches, and your ex's number. "
    "Drop me once and the whole group chat finds out."
)

MAX_CHARS = 200


def main() -> None:
    line = LINE

    # Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
    assert isinstance(line, str) and line.strip(), "line must be non-blank"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, over {MAX_CHARS}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert not line.endswith((" ", "\t")), "no trailing whitespace"
    line.encode("utf-8").decode("utf-8")  # UTF-8 round-trip

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

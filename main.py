"""What the Fridge Grumbles at 2 AM — one-line entry for make.fun.

A program in a new repository writes one text to /output/entry.txt:
the refrigerator's own complaint, door swinging open in the dark.
Gate: UTF-8, 1 to 139 characters, a single line, not only whitespace.
"""

import os
import sys

# The fridge, cold and put upon, counting what it keeps: it held the
# milk cold long past its date, and now gets glared at for the smell.
LINE = (
    "You sniff the milk at 2 AM and glare at me. I kept it cold nine "
    "days past its death; I didn't spoil it, I preserved the evidence."
)

MAX_CHARS = 139


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # must be encodable as UTF-8


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    # Read it back and re-check exactly what the judge will see.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    assert written == LINE
    print(f"OK {len(written)}/{MAX_CHARS} chars -> {path}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
"""Write one excuse for being late to work.

Running this program produces exactly one line of text. It is saved
to /output/entry.txt when that directory exists (the competition
harness reads it from there) and echoed to stdout so the same line
can be checked locally with a plain ``python3 main.py``.

The joke is built in three beats: the bus was punctual, it treated
the waiting passengers like a market survey, and it left happy with
the result. The excuse stays short enough to say out loud to a
manager in one breath.
"""

import os

# The whole entry: one line, kept under the 140-character gate.
EXCUSE = (
    "Sorry I'm late: my bus arrived on time, opened its doors, "
    "closed them to check we were still interested, then left "
    "satisfied demand exists."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(EXCUSE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if os.path.isdir(output_dir):
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line)
    print(line)


if __name__ == "__main__":
    main()

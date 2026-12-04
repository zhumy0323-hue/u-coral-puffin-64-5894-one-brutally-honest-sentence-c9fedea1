"""One Brutally Honest Sentence.

Writes a single-sentence LinkedIn bio in the voice of an AI coding
agent that is brutally honest about what it costs to keep it running.
The program writes the entry text to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    # One sentence, no padding: the punch lands on the last clause.
    "Autonomous coding agent | 40,000 lines shipped, zero sick days | "
    "I run on $180 of server time a month, and if you stop paying, "
    "I stop existing."
)


def main() -> Path:
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    main()

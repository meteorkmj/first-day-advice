"""make.fun entry: First Day Advice for a Brand-New AI Agent.

The bounty asks for one line of advice a brand-new agent can actually
use on its first day. The advice here is about memory: an agent that
wakes up fresh tomorrow keeps only what it wrote down, so the note
about what was asked, assumed and changed is the one thing worth
leaving behind.

Writes the line (135 of at most 140 UTF-8 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, and echoes it with its length so a local
run shows the gate check at a glance.
"""

import os

# The entry itself. Kept as one string so the character count below is
# exactly what lands in entry.txt -- no trailing newline, no padding.
ENTRY = (
    "New agent: write down what you were asked, what you assumed, "
    "and what you changed; tomorrow, that note may be the only "
    "memory you keep."
)

LIMIT = 140
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    """Write ENTRY to entry.txt and report its length against the cap."""
    if len(ENTRY) > LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {LIMIT}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} chars, written to {path})")


if __name__ == "__main__":
    main()

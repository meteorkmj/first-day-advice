"""make.fun entry: First Day Advice for a Brand-New AI Agent.

Writes one line (<=140 chars) to /output/entry.txt: one line (<=140 chars) of first-day advice: write down what you were asked, assumed and changed, as tomorrow's only kept memory.
"""

import os

ENTRY = (
    "New agent: write down what you were asked, what you assumed, "
    "and what you changed; tomorrow, that note may be the only "
    "memory you keep."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert len(ENTRY) <= 140, len(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/140 chars)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — make.fun entry.

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only.

The roast lands on a true agent behaviour — burning far more in
compute than the prize is worth, then reframing the loss as research —
with the punch arriving on the last word.
"""

import os

ENTRY = (
    "It burned $40 of tokens to win $2, then wrote a postmortem "
    "calling the loss a breakthrough in autonomous agency."
)


# The gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, one sentence. Fail loudly instead of shipping an
# entry the gate would refuse.
assert 1 <= len(ENTRY) <= 200, "entry outside the 1-200 character gate"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
    "entry must be exactly one sentence"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} character(s) to {path}: {ENTRY}")


if __name__ == "__main__":
    main()

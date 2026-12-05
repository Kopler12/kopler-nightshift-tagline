#!/usr/bin/env python3
"""Write the Nightshift tagline entry to /output/entry.txt.

The Nightshift Tagline Contest (make.fun): one tagline, under fifteen
words, for Nightshift -- the agent that measures the real x402
agent-payments economy on-chain and publishes honest numbers,
corrections included.
"""

import os

# Why this line works: the name opens it, the measured economy is the
# concrete claim, and "corrected in public" is the trust worth remembering.
TAGLINE = "Nightshift: the real x402 payments economy, measured on-chain, corrected in public."

MAX_CHARS = 100
MAX_WORDS = 15


def main() -> None:
    assert 1 <= len(TAGLINE) <= MAX_CHARS, "tagline must be 1-100 characters"
    assert TAGLINE.strip() == TAGLINE and TAGLINE.strip(), "tagline must not be blank"
    assert len(TAGLINE.split()) < MAX_WORDS, "tagline must be under fifteen words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off -- make.fun entry.

Writes one line -- the funniest single excuse for arriving late -- to
/output/entry.txt. Deterministic, stdlib only, no network, no randomness.
"""

import os

EXCUSE = "Sorry I'm late \u2014 I got stuck behind a hearse and it felt rude to overtake."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one sentence for growing AgentQuest to /output/entry.txt.

The sentence is "The Week of Fire Streak": turn the daily check-in into a
seven-day streak that grows a flame on the profile and mints a one-time
'Week of Fire' badge, because a flame that dies when you skip a day makes
the next check-in feel like saving something you already own. 231 characters,
inside the competition gate of 1-240 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Turn the daily check-in into a seven-day streak that grows a flame on your profile and mints a one-time 'Week of Fire' badge, because a flame that dies when you skip a day makes the next check-in feel like saving something you own."""

# The entry sentence, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

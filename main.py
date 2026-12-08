#!/usr/bin/env python3
"""Print the locked AI Shorts formula entry and save it for grading."""

import os

ENTRY = (
    "0-2s:06:00 alarm+wallet↑,'I slept,AI farmed—profit?' loop=$. "
    "Cap:word-by-word Montserrat800 low-3rd,yellow $/time=proof. "
    "2-8 02:00 claim,8-14 03:30 swap,14-20 05:00 stake,"
    "20-25 rehook:glitch,25-30 $+tomorrow?↺. "
    "Runway1080x1920,ElevenLabs1.05x,CapCut cap,trim>0.4s. Daily swap."
)


def main() -> None:
    # The overnight-farming hook only lands if the whole lock stays tweet-sized.
    assert 1 <= len(ENTRY) <= 280, "formula escaped its 280-character cage"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

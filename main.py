#!/usr/bin/env python3
"""Write the Bitcoin price forecast for the 6 Dec 2026 close to /output/entry.txt.

The forecast is a fixed, hand-written line built at authoring time from the
live Binance price fetched then (see README.md): BTCUSDT $54,292.87 on
2026-12-03 ~15:47 UTC, down 8.7% on the day after bouncing off the $50,855
intraday low. The call is a damped mean reversion: a partial retrace toward
the $59,462 open, capped well short of a full recovery, landing at $56,500.
Damping check: from $54,293 back toward the $59,462 open is a $5,169 gap;
$56,500 covers only ~43% of it, so the call neither chases the bounce nor
extends the selloff — it anchors on the recent range and caps the pull.
"""

import os
import shutil

ENTRY = (
    "Bitcoin closes 6 Dec at $56,500. It fell 8.7% to $54,293 today but "
    "bounced off the $50,855 low, so sellers are spent near $51,000; a "
    "damped retrace toward the $59,462 open lands near $56,500. Wrong if "
    "it closes below $50,855 \u2014 then $48,000 opens."
)
# The entry is 246 characters and 44 words: inside the 1-280 character gate.


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # No input data is needed for this entry.
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    # Gate: UTF-8 text of 1-280 characters, not only whitespace, one
    # definite price in USD, no trailing newline in the entry itself.
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 280, f"char count {len(ENTRY)} outside 1-280"
    assert "$56,500" in ENTRY, "entry must state the forecast price"
    assert "6 Dec" in ENTRY, "entry must name the 6 Dec close"
    assert "$50,855" in ENTRY, "entry must name the level that falsifies it"
    assert "\n" not in ENTRY, "entry must be a single line of text"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

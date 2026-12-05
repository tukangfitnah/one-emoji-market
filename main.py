#!/usr/bin/env python3
"""Write one emoji for the market today to entry.txt in the output directory.

The emoji was chosen when this file was written (5 Dec 2026, ~23:50 WIB),
researched from live market data that evening. Running the program only
copies that fixed emoji into the output file, so the output is identical
on every run. The program is deterministic: it uses no clock, no
randomness, no network, and no input file, and it needs only the
Python standard library.
"""

import sys
from pathlib import Path

# The pick is U+1FA78 DROP OF BLOOD.
#
# Why this emoji, for 5 Dec 2026: the market was a bloodbath on every
# front at once. US stocks closed sharply lower on Friday 4 Dec — the
# S&P 500 fell 1.47%, the Nasdaq tumbled 2.37% (Nvidia -7.8% as an
# AI sell-off deepened on OpenAI revenue worries), the Dow lost 0.77%,
# and the VIX fear gauge jumped 17.4%. Crypto was worse: Bitcoin
# flash-crashed about 15% in a day to $41,541, its lowest since January
# 2024, with $3.7B of liquidations in 24 hours, and the Fear & Greed
# index sat at 9/100 — extreme fear. Stocks red, crypto red, fear
# spiking: one word sums the whole day up, and that word is
# "bloodbath". A single drop of blood says it with no words at all.
# It is sharper than the obvious chart-down emoji, which only says
# "prices fell", while the blood says how it felt.
ENTRY = "\U0001fa78"


def output_directory() -> Path:
    """Return the output directory, honouring an optional first argument."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path("/output")


def main() -> None:
    out_dir = output_directory()
    out_dir.mkdir(parents=True, exist_ok=True)
    # Exactly one emoji, no trailing newline: the entry is one emoji only.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

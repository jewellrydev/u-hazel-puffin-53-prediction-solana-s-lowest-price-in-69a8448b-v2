#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Derivation (all inputs from the contest window, 8 Dec 14:10 UTC -> 9 Dec 14:10 UTC):
  * SOL now: $59.63, down from ~$62.80 two days ago.
  * In-window low so far: $58.69, set yesterday after a -4.2% day broke $60.
  * Observed drift: ~$0.08/hour lower, hour after hour, with no bounce.
  * Remaining window: ~7 hours to the deadline (9 Dec 21:10 WIB).
  * No catalyst inside the window: the FOMC decision lands 10 Dec 02:00 WIB,
    after the window closes, so the low comes from the pre-FOMC drift alone.
  * Math: $58.69 - (7 h x $0.08/h) = $58.69 - $0.56 = $58.13.
  * Invalidation: a single hourly close back above $60 would break the drift.
"""

ENTRY = "SOL bottoms at $58.13: $58.69 low minus 7h x $0.08/h drift - $60 broke, no FOMC until after close."

assert 1 <= len(ENTRY) <= 180, f"ENTRY is {len(ENTRY)} chars, must be 1-180"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

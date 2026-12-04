#!/usr/bin/env python3
"""Bitcoin Price Call entry for make.fun.

Writes one short BTC/USD forecast (<= 280 characters) to /output/entry.txt.

Research behind the call (4 Dec 2026, ~10:30 WIB, from public market data
and news; the program itself makes no network requests at runtime):
  - BTC ~$52,500, after the NSA/CISA post-quantum cryptography warnings
    (Dec 2-3) flushed it from ~$59,800 to a $50,923 low in under 48 hours,
    with $2.64B of leveraged positions liquidated.
  - The NSA/CISA/White House statement itself says the advances present no
    immediate and widespread threat, and analysts note the network can adapt:
    the drop reads as panic capitulation, not a broken chain.
  - Capitulation flushes typically retrace part of the drop. Half of the
    $59,800 -> $50,923 flush retraced lands at ~$55,100, the cited
    near-term resistance, so the call sits just under it.
  - Invalidation: a fresh NSA escalation, or a break below the $50,900 low.

The forecast is a fixed string: deterministic, stdlib-only, no I/O beyond
writing the output file.
"""

import os

ENTRY = (
    "Bitcoin $54,800, 21:00 WIB 5 Dec 2026. NSA quantum warning flushed "
    "BTC $59,800\u2192$50,923, liquidating $2.64B \u2014 panic, not a broken "
    "network. Capitulation bounces retrace half the flush to $55,100 "
    "resistance, so just under it. New NSA escalation or a break below "
    "$50,900 voids this."
)


def main() -> None:
    # Gate guard: the house scorer rejects anything outside 1-280 chars,
    # so fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-280")
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

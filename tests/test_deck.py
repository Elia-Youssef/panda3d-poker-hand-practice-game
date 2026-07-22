"""Headless tests for the deck: completeness, uniqueness, and valid deals.

Run: python test_deck.py
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "project"))

import deck            # noqa: E402


def run():
    failures = 0

    full = deck.make_deck()
    if len(full) != 52:
        print("FAIL  deck has %d cards, expected 52" % len(full))
        failures += 1
    else:
        print("PASS  deck has 52 cards")

    identities = {(c.value, c.suit) for c in full}
    if len(identities) != 52:
        print("FAIL  deck has duplicate cards (%d unique)" % len(identities))
        failures += 1
    else:
        print("PASS  all 52 cards are unique rank-suit identities")

    if {c.suit for c in full} != set(deck.SUITS):
        print("FAIL  deck is missing a suit")
        failures += 1
    elif {c.value for c in full} != set(deck.RANK_VALUES):
        print("FAIL  deck is missing a rank")
        failures += 1
    else:
        print("PASS  deck covers 4 suits x 13 ranks")

    # Deal 5 distinct cards, many times, never a duplicate within a hand.
    rng = random.Random(2026)
    bad = 0
    for _ in range(50000):
        h = deck.deal(5, rng=rng)
        if len(h) != 5 or len({(c.value, c.suit) for c in h}) != 5:
            bad += 1
    if bad:
        print("FAIL  %d of 50000 deals had a duplicate or wrong count" % bad)
        failures += 1
    else:
        print("PASS  50000 deals each returned 5 distinct cards")

    print("\n%s  (%d failure(s))" % ("ALL PASS" if failures == 0 else "FAILURES", failures))
    return failures


if __name__ == "__main__":
    sys.exit(1 if run() else 0)

"""Headless unit tests for evaluator.evaluate_hand and deck rank handling.

Covers every one of the ten categories plus the tricky boundaries: the low-Ace
wheel, the wheel as a straight flush (not a Royal), an Ace-high straight, and the
pair/trips/two-pair/full-house multiplicity edges. Run: python test_evaluator.py
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "project"))

import deck            # noqa: E402
import evaluator       # noqa: E402

_LABEL_TO_VALUE = {v: k for k, v in deck.RANK_LABELS.items()}


def hand(*codes):
    """Build a hand from short codes like '10H', 'AS', 'KD'."""
    cards = []
    for code in codes:
        rank, suit = code[:-1], code[-1]
        cards.append(deck.Card(_LABEL_TO_VALUE[rank], suit))
    return cards


CASES = [
    ("Royal Flush",      hand("10H", "JH", "QH", "KH", "AH")),
    ("Straight Flush",   hand("6C", "7C", "8C", "9C", "10C")),
    ("Straight Flush",   hand("AS", "2S", "3S", "4S", "5S")),   # wheel, same suit -> not Royal
    ("Four of a Kind",   hand("9H", "9S", "9D", "9C", "2H")),
    ("Full House",       hand("4H", "4S", "4D", "7C", "7H")),
    ("Flush",            hand("2H", "5H", "8H", "JH", "KH")),   # same suit, not consecutive
    ("Straight",         hand("5H", "6S", "7D", "8C", "9H")),
    ("Straight",         hand("AS", "2H", "3D", "4C", "5S")),   # wheel, mixed suits
    ("Straight",         hand("10D", "JS", "QH", "KC", "AD")),  # Ace-high straight, mixed suits
    ("Three of a Kind",  hand("7H", "7S", "7D", "2C", "9H")),
    ("Two Pair",         hand("3H", "3S", "8D", "8C", "KH")),
    ("Pair",             hand("10H", "10S", "4D", "7C", "9H")),
    ("High Card",        hand("2H", "5S", "8D", "JC", "KH")),
]


def run():
    failures = 0
    for expected, cards in CASES:
        got = evaluator.evaluate_hand(cards)
        ok = got == expected
        failures += 0 if ok else 1
        print("%-5s %-16s expected=%-16s got=%s"
              % ("PASS" if ok else "FAIL", "[" + " ".join(c.rank_label + c.suit for c in cards) + "]",
                 expected, got))

    # Every dealt hand must evaluate to one of the ten known categories.
    rng = __import__("random").Random(12345)
    valid = set(evaluator.CATEGORIES_BEST_TO_LOWEST)
    for _ in range(20000):
        name = evaluator.evaluate_hand(deck.deal(5, rng=rng))
        if name not in valid:
            print("FAIL  unexpected category:", name)
            failures += 1
            break
    else:
        print("PASS  20000 random hands all evaluate to a known category")

    # Wrong card count must be rejected.
    try:
        evaluator.evaluate_hand(hand("2H", "3H", "4H"))
        print("FAIL  evaluate_hand accepted 3 cards")
        failures += 1
    except ValueError:
        print("PASS  evaluate_hand rejects a non-5-card hand")

    print("\n%s  (%d failure(s))" % ("ALL PASS" if failures == 0 else "FAILURES", failures))
    return failures


if __name__ == "__main__":
    sys.exit(1 if run() else 0)

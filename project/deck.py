"""Standard 52-card deck and dealing.

Pure Python, no Panda3D imports, so it can be unit-tested headless. A Card holds a
numeric rank value (2..10, J=11, Q=12, K=13, A=14) and a one-letter suit. Ace is
stored high; the low-Ace wheel (A-2-3-4-5) is handled in evaluator.py, not here.
"""

import random

# Rank values, low to high. Ace is 14 (high); the evaluator also treats it as 1
# for the A-2-3-4-5 straight.
RANK_VALUES = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
RANK_LABELS = {
    2: "2", 3: "3", 4: "4", 5: "5", 6: "6", 7: "7", 8: "8", 9: "9", 10: "10",
    11: "J", 12: "Q", 13: "K", 14: "A",
}
SUITS = ["S", "H", "D", "C"]   # spades, hearts, diamonds, clubs
RED_SUITS = ("H", "D")         # hearts + diamonds print red; spades + clubs print black


class Card:
    """One playing card: a rank value plus a suit letter."""

    __slots__ = ("value", "suit")

    def __init__(self, value, suit):
        self.value = value
        self.suit = suit

    @property
    def rank_label(self):
        """Display rank: A, 2-10, J, Q, K."""
        return RANK_LABELS[self.value]

    @property
    def is_red(self):
        """True for hearts and diamonds (drawn red), False for spades/clubs (black)."""
        return self.suit in RED_SUITS

    def __repr__(self):
        return "Card(%s%s)" % (self.rank_label, self.suit)

    def __eq__(self, other):
        return (isinstance(other, Card)
                and self.value == other.value and self.suit == other.suit)

    def __hash__(self):
        return hash((self.value, self.suit))


def make_deck():
    """Return a fresh, ordered 52-card deck (every rank in every suit, no duplicates)."""
    return [Card(value, suit) for suit in SUITS for value in RANK_VALUES]


def deal(count=5, rng=None):
    """Deal `count` distinct cards from a fresh deck.

    Uses sampling without replacement, so a dealt hand can never contain the same
    rank-suit card twice. `rng` lets tests inject a seeded random.Random.
    """
    source = rng if rng is not None else random
    return source.sample(make_deck(), count)

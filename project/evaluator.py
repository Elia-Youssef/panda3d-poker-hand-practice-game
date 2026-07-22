"""Best poker hand category for exactly 5 cards.

Pure Python, no Panda3D imports, so the single most important piece of logic in
the game can be unit-tested without opening a window. The display labels here are
the exact spellings shown on screen and named in the task prompt and rubric.
"""

from collections import Counter

# The ten category labels, in the exact spelling the game displays.
HIGH_CARD = "High Card"
PAIR = "Pair"
TWO_PAIR = "Two Pair"
THREE_OF_A_KIND = "Three of a Kind"
STRAIGHT = "Straight"
FLUSH = "Flush"
FULL_HOUSE = "Full House"
FOUR_OF_A_KIND = "Four of a Kind"
STRAIGHT_FLUSH = "Straight Flush"
ROYAL_FLUSH = "Royal Flush"

# Best to lowest, handy for tests and any future ranking comparison.
CATEGORIES_BEST_TO_LOWEST = [
    ROYAL_FLUSH, STRAIGHT_FLUSH, FOUR_OF_A_KIND, FULL_HOUSE, FLUSH,
    STRAIGHT, THREE_OF_A_KIND, TWO_PAIR, PAIR, HIGH_CARD,
]


def _straight_high(values):
    """Return the straight's high-card value if the 5 ranks form a straight, else None.

    Handles the low-Ace wheel A-2-3-4-5, which is the only straight where the Ace
    counts low; that hand reports a high card of 5.
    """
    unique = sorted(set(values))
    if len(unique) != 5:
        return None
    if unique[-1] - unique[0] == 4:
        return unique[-1]
    if unique == [2, 3, 4, 5, 14]:   # the wheel: A counts as 1
        return 5
    return None


def evaluate_hand(cards):
    """Return the best poker category label for a list of 5 Card objects."""
    if len(cards) != 5:
        raise ValueError("evaluate_hand expects exactly 5 cards, got %d" % len(cards))

    values = [c.value for c in cards]
    suits = [c.suit for c in cards]

    # Multiplicities of the ranks, most common first: [4,1], [3,2], [3,1,1],
    # [2,2,1], [2,1,1,1], or [1,1,1,1,1].
    counts = sorted(Counter(values).values(), reverse=True)
    is_flush = len(set(suits)) == 1
    high = _straight_high(values)
    is_straight = high is not None

    if is_flush and is_straight:
        return ROYAL_FLUSH if high == 14 else STRAIGHT_FLUSH
    if counts[0] == 4:
        return FOUR_OF_A_KIND
    if counts == [3, 2]:
        return FULL_HOUSE
    if is_flush:
        return FLUSH
    if is_straight:
        return STRAIGHT
    if counts[0] == 3:
        return THREE_OF_A_KIND
    if counts == [2, 2, 1]:
        return TWO_PAIR
    if counts[0] == 2:
        return PAIR
    return HIGH_CARD

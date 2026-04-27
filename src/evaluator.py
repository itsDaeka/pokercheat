from itertools import combinations
from collections import Counter
from .card import Card


def evaluate_hand(five_cards: list[Card]) -> tuple:
    """
    Returns a comparable score tuple for exactly 5 cards.
    Higher tuple = stronger hand. Tiebreakers are fully encoded in the tuple.
    """
    ranks = sorted((c.rank for c in five_cards), reverse=True)
    suits = [c.suit for c in five_cards]
    counts = Counter(ranks)
    freq = sorted(counts.values(), reverse=True)   # e.g. [3,2] for full house
    groups = sorted(counts.keys(), key=lambda r: (counts[r], r), reverse=True)

    is_flush = len(set(suits)) == 1
    is_straight, straight_high = _check_straight(ranks)

    # Royal Flush
    if is_flush and is_straight and straight_high == 14:
        return (9, 14)

    # Straight Flush
    if is_flush and is_straight:
        return (8, straight_high)

    # Four of a Kind
    if freq == [4, 1]:
        return (7, groups[0], groups[1])

    # Full House
    if freq == [3, 2]:
        return (6, groups[0], groups[1])

    # Flush
    if is_flush:
        return (5, *ranks)

    # Straight
    if is_straight:
        return (4, straight_high)

    # Three of a Kind
    if freq == [3, 1, 1]:
        return (3, groups[0], groups[1], groups[2])

    # Two Pair
    if freq == [2, 2, 1]:
        return (2, groups[0], groups[1], groups[2])

    # One Pair
    if freq == [2, 1, 1, 1]:
        return (1, groups[0], groups[1], groups[2], groups[3])

    # High Card
    return (0, *ranks)


def best_hand_from_seven(seven_cards: list[Card]) -> tuple:
    return max(evaluate_hand(list(combo)) for combo in combinations(seven_cards, 5))


def _check_straight(sorted_ranks: list[int]) -> tuple[bool, int]:
    unique = sorted(set(sorted_ranks), reverse=True)
    if len(unique) < 5:
        return False, 0
    for i in range(len(unique) - 4):
        window = unique[i:i + 5]
        if window[0] - window[4] == 4:
            return True, window[0]
    # Wheel: A-2-3-4-5 (Ace plays low)
    if set([14, 2, 3, 4, 5]).issubset(set(sorted_ranks)):
        return True, 5
    return False, 0

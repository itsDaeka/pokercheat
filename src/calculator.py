from itertools import combinations
from .card import Card, full_deck
from .evaluator import best_hand_from_seven


def calculate_odds(my_hole: list[Card], community: list[Card]) -> dict:
    """
    Brute-force win/tie/lose probability against one random opponent.
    community must have 3, 4, or 5 cards (Flop / Turn / River).
    """
    known = set(my_hole) | set(community)
    remaining = [c for c in full_deck() if c not in known]

    cards_needed = 5 - len(community)

    wins = ties = losses = 0

    for board_extra in combinations(remaining, cards_needed):
        board = list(community) + list(board_extra)
        my_score = best_hand_from_seven(my_hole + board)

        opp_pool = [c for c in remaining if c not in board_extra]

        for opp_hole in combinations(opp_pool, 2):
            opp_score = best_hand_from_seven(list(opp_hole) + board)
            if my_score > opp_score:
                wins += 1
            elif my_score == opp_score:
                ties += 1
            else:
                losses += 1

    total = wins + ties + losses
    return {
        'win':  round(wins  / total * 100, 2),
        'tie':  round(ties  / total * 100, 2),
        'lose': round(losses / total * 100, 2),
        'scenarios': total,
    }

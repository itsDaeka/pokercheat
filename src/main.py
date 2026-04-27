import argparse
import sys
from .card import parse_card
from .calculator import calculate_odds


def parse_cards(token_string: str) -> list:
    tokens = token_string.strip().split()
    return [parse_card(t) for t in tokens]


def main():
    parser = argparse.ArgumentParser(
        prog='pokercheat',
        description='Texas Hold\'em win probability calculator (heads-up, exact enumeration)',
    )
    parser.add_argument(
        '--hole', required=True,
        help='Your 2 hole cards, e.g. "As Kh"',
    )
    parser.add_argument(
        '--community', required=True,
        help='3, 4, or 5 community cards (Flop/Turn/River), e.g. "Qd Jc Ts"',
    )
    args = parser.parse_args()

    try:
        hole = parse_cards(args.hole)
        community = parse_cards(args.community)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if len(hole) != 2:
        print(f"Error: --hole must contain exactly 2 cards, got {len(hole)}", file=sys.stderr)
        sys.exit(1)

    if len(community) not in (3, 4, 5):
        print(f"Error: --community must contain 3, 4, or 5 cards, got {len(community)}", file=sys.stderr)
        sys.exit(1)

    all_cards = hole + community
    if len(all_cards) != len(set(all_cards)):
        print("Error: duplicate cards detected in input", file=sys.stderr)
        sys.exit(1)

    stage = {3: 'Flop', 4: 'Turn', 5: 'River'}[len(community)]
    print(f"\nYour hand : {' '.join(str(c) for c in hole)}")
    print(f"Community : {' '.join(str(c) for c in community)}  [{stage}]")
    print(f"\nCalculating... (this may take a few seconds on Flop)")

    result = calculate_odds(hole, community)

    print(f"\nScenarios evaluated : {result['scenarios']:,}")
    print(f"Win  : {result['win']:>6.2f}%")
    print(f"Tie  : {result['tie']:>6.2f}%")
    print(f"Lose : {result['lose']:>6.2f}%")


if __name__ == '__main__':
    main()

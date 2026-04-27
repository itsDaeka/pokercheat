from dataclasses import dataclass

RANKS = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7,
         '8': 8, '9': 9, 'T': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14}
SUITS = {'h', 'd', 'c', 's'}
RANK_NAMES = {v: k for k, v in RANKS.items()}


@dataclass(frozen=True)
class Card:
    rank: int
    suit: str

    def __str__(self):
        return f"{RANK_NAMES[self.rank]}{self.suit}"

    def __repr__(self):
        return str(self)


def parse_card(s: str) -> Card:
    s = s.strip()
    if len(s) != 2:
        raise ValueError(f"Invalid card '{s}': expected format like 'As', 'Kh', 'Td'")
    rank_str, suit = s[0].upper(), s[1].lower()
    if rank_str not in RANKS:
        raise ValueError(f"Invalid rank '{rank_str}' in '{s}': valid ranks are {list(RANKS)}")
    if suit not in SUITS:
        raise ValueError(f"Invalid suit '{suit}' in '{s}': valid suits are h d c s")
    return Card(RANKS[rank_str], suit)


def full_deck() -> list[Card]:
    return [Card(rank, suit) for rank in RANKS.values() for suit in SUITS]

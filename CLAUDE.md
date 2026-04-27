# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the calculator

```bash
# Activate venv (Windows)
.venv\Scripts\activate

# Run (must be invoked as a module from the pokercheat/ root)
python -m src.main --hole "As Kh" --community "Qd Jc Ts"
python -m src.main --hole "Ah Kh" --community "Qh Jh 2s"        # Flop (~few seconds)
python -m src.main --hole "As Kd" --community "Qh Jc 2s 3d"     # Turn
python -m src.main --hole "As Ad" --community "Kh Qd Jc Ts 2h"  # River (instant)
```

Card shorthand: rank + suit, e.g. `As` (Ace of Spades), `Td` (Ten of Diamonds), `2h`. Ranks: `2–9 T J Q K A`. Suits: `h d c s`.

## Architecture

The pipeline is: **CLI → calculator → evaluator → card primitives**.

**`src/card.py`** — Foundation. `Card` is a frozen dataclass `(rank: int, suit: str)`. Ranks are stored as integers (2–14). `full_deck()` returns all 52 cards; `parse_card(s)` converts shorthand strings.

**`src/evaluator.py`** — Hand strength. `evaluate_hand(five_cards)` returns a comparable tuple `(hand_rank, *kickers)` where Python tuple comparison directly resolves all tiebreakers — no separate comparison logic needed. `best_hand_from_seven(seven_cards)` takes `max()` over all C(7,5)=21 five-card combinations. The wheel straight (A-2-3-4-5) is handled as a special case returning high card 5.

**`src/calculator.py`** — Enumeration. `calculate_odds(my_hole, community)` enumerates every possible board completion then every possible opponent two-card hand, comparing score tuples. Heads-up only (one opponent). Supports Flop (3 community cards, ~1M scenarios), Turn (4 cards, ~45K), River (5 cards, ~990).

**`data/hand_rankings.json`** — Human-readable reference mapping hand names to their numeric ranks (0–9). Not used at runtime; exists for display/reference purposes.

## Key design decisions

- **Score tuples encode tiebreakers directly.** `groups` in `evaluate_hand` is sorted by `(frequency, rank)` descending, so the tuple elements naturally resolve ties at every hand level without additional logic.
- **No external dependencies.** Pure stdlib (`itertools`, `collections`, `argparse`). Do not add packages unless necessary.
- **Module invocation required.** The `src/` package uses relative imports, so always run as `python -m src.main`, never `python src/main.py`.
- **Computational cost scales with missing community cards.** Flop is ~100× slower than River. If adding pre-flop support, Monte Carlo will be necessary.

## Git workflow

Push every change to `origin/main` (https://github.com/itsDaeka/pokercheat). Commit messages should follow the pattern already established: one-line imperative summary, blank line, then bullet points for non-obvious details.

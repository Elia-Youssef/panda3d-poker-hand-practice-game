# Poker Hand Practice

[![Python 3](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Panda3D 1.10.16](https://img.shields.io/badge/Panda3D-1.10.16-E34F26)](https://www.panda3d.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> Runtime source lives in `project/`. Commands that use `main.py` or `requirements.txt`
> should be run from that directory unless the command explicitly starts at the repository root.

![A five-card straight rendered entirely with Panda3D primitives](project/docs/images/straight-hand.png)

A small, self-contained Panda3D game for practising poker hand recognition. A flat
green table holds five cards in a row. Deal a random hand from a standard 52-card
deck, read the rank and suit of each card, and see the best poker hand named for
you. A counter tracks how many hands you have dealt.

There is no betting and there are no chips. This is a recognition drill, not a
gambling game.

## Run

```
pip install -r requirements.txt      # Panda3D 1.10.13 or newer
python main.py
```

The window opens at 1280x720. No internet, downloads, or external files are needed.
Built and tested on Panda3D 1.10.16 with Python 3.13; it uses only long-stable
1.10.x APIs, so 1.10.13 or newer is sufficient.

## Controls

- **Deal** button - turns all five cards face-up to a new random hand and adds 1 to
  the "Hands Dealt" counter.
- **Restart** button - resets the counter to 0 and deals a fresh face-up hand.
- Close the window to quit.

## Reading a card

Each face-up card is a white card showing its rank above its suit letter:

- Rank: `A`, `2`-`10`, `J`, `Q`, `K`.
- Suit: `S` spades, `H` hearts, `D` diamonds, `C` clubs.
- Hearts and diamonds are printed in red; spades and clubs in black.

Face-down cards show a plain solid blue back.

## Hand categories

The game names the best of the ten standard categories, best to lowest:

`Royal Flush`, `Straight Flush`, `Four of a Kind`, `Full House`, `Flush`,
`Straight`, `Three of a Kind`, `Two Pair`, `Pair`, `High Card`.

The Ace plays high (10-J-Q-K-A) and low (A-2-3-4-5, the "wheel") for straights.

## Project layout

| File | Role |
|------|------|
| `main.py` | Entry point: `PokerApp(ShowBase)` builds the table, cards, HUD, and buttons and wires Deal/Restart. |
| `deck.py` | `Card` plus the 52-card deck and dealing (no duplicate cards). Pure Python. |
| `evaluator.py` | `evaluate_hand(cards)` returns the best category name. Pure Python, unit-testable. |
| `cards_view.py` | Builds and updates one card's primitives + text; reuses nodes across deals. |
| `theme.py` | All constants: window, colours, geometry, layout, and on-screen text. |
| `Config.prc` | Window title/size and disabled audio (also set in code). |

## Verification

The deck and evaluator are covered by deterministic unit checks, with an
offscreen Panda3D launch check for the complete application:

```bash
python -B tests/test_deck.py
python -B tests/test_evaluator.py
python -B tests/smoke_launch.py
```

## Assets

None. The table, cards, card faces and backs, and all text are built from Panda3D
primitives (`CardMaker` quads) and the engine's built-in font. The game ships no
images, models, audio, or font files and loads none at runtime.

## License

The original source code and documentation are available under the [MIT License](LICENSE).
Third-party assets, where present, retain the terms recorded in the asset notice.

# War | A Python card game

Play **War** against the computer in your terminal. Each player starts with 26 cards. The higher card wins the round, but a tie can put ten cards on the line.

I built this game to practice **object-oriented programming (OOP)** in Python. When a player draws a card, which object should remove it from the deck?

![Both players reveal a seven, hide three cards each, then reveal an ace and a king. The ace wins all ten cards.](docs/war-round.svg)

## How a round works

Each player turns over the top card. Aces are high, twos are low, and suits have no effect on the winner. The winner puts all the cards from the round at the bottom of their deck.

Here's how the example above plays out.

| Step | You | Computer | Cards on the table |
| --- | --- | --- | ---: |
| Both cards have the same rank | 7 ♥ | 7 ♣ | 2 |
| Each player puts three cards face down | 3 hidden | 3 hidden | 8 |
| Both players reveal another card | A ♥ | K ♣ | 10 |

**You win all 10 cards.** Another tie would start another war, with every card still on the table.

### When cards run low

- If either player has fewer than four cards left after a tie, both hide fewer cards so each can still reveal one.
- If only one player runs out of cards, the other wins. If both run out on the same tie, the game ends in a draw.
- If both decks return to a previous order of ranks, the game also ends in a draw. The decks are shuffled only once, so the same rounds would repeat forever.

## How the objects work together

The **deck** removes the card. The game asks a player for a card, and the player delegates that task to their deck.

![WarCardGame calls Player.draw_card(), which calls Deck.draw(). The ace of hearts travels back through Player to the game.](docs/draw-card.svg)

| Class | Responsibility |
| --- | --- |
| [`WarCardGame`](war_card_game.py) | Deals the cards, resolves ties and detects the end of the game. |
| [`Player`](player.py) | Holds a name and a personal deck. Both opponents use this class. |
| [`Deck`](deck.py) | Builds and shuffles the deck, draws from the top and adds cards at the bottom. |
| [`Card`](card.py) | Pairs a numeric value with a suit and displays ranks such as King or Ace. |
| [`Suit`](suit.py) | Maps each suit name to its symbol, such as `hearts` to ♥. |

### Three OOP ideas I practiced

- **Composition.** A `Player` has a `Deck`, a `Deck` holds `Card` objects, and each `Card` has a `Suit`.
- **Encapsulation.** Only `Deck` needs to know which end of its internal list represents the top. Other objects use `draw()`, `add()` and `size`.
- **Delegation.** `Player.draw_card()` calls `self.deck.draw()`. This keeps the rule for drawing from an empty deck in one place.

To follow a round in the code, start in [`main.py`](main.py) and step into `WarCardGame.start_battle()`.

## Run the tests

Run the full suite from the repository root.

```bash
python -m unittest -v
```

The eight tests in [`test_war_card.py`](test_war_card.py) cover the initial deal, empty decks, ties and repeated positions. To reproduce the round in the illustration, the test below gives each player five cards in a fixed order and checks that the winner collects all ten.

```bash
python -m unittest -v test_war_card.BattleTests.test_war_awards_all_ten_cards
```

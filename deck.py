"""Build, shuffle and draw playing cards."""

import random

from card import Card
from suit import Suit


class Deck:
    """Store cards with the top of the deck at the end of the list."""

    SUITS = tuple(Suit.SYMBOLS)

    def __init__(self, is_empty=False):
        self._cards = []
        if not is_empty:
            self.build()

    @property
    def size(self):
        return len(self._cards)

    @property
    def ranks(self):
        """Return the card values in draw order, without changing the deck."""
        return tuple(card.value for card in reversed(self._cards))

    def build(self):
        """Reset the deck to 52 cards in suit and rank order."""
        self._cards.clear()
        for suit in self.SUITS:
            for value in range(2, 15):
                self._cards.append(Card(Suit(suit), value))

    def show(self):
        for card in self._cards:
            card.show()

    def shuffle(self):
        random.shuffle(self._cards)

    def draw(self):
        """Remove the top card, or return None if the deck is empty."""
        if self._cards:
            return self._cards.pop()
        return None

    def add(self, card):
        """Put a card at the bottom so it is drawn after the others."""
        if card is None:
            raise ValueError("Cannot add a missing card to the deck.")
        self._cards.insert(0, card)

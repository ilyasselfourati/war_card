"""Playing cards for the game of War."""


class Card:
    """Represent a card with a suit and a value from 2 to 14 (Ace)."""

    SPECIAL_CARDS = {11: "Jack", 12: "Queen", 13: "King", 14: "Ace"}

    def __init__(self, suit, value):
        self._suit = suit
        self._value = value

    @property
    def suit(self):
        return self._suit

    @property
    def value(self):
        return self._value

    def show(self):
        """Print the card, for example 'Ace of Spades ♠'."""
        rank = self.SPECIAL_CARDS.get(self.value, self.value)
        print(f"{rank} of {self.suit.description.capitalize()} "
              f"{self.suit.symbol}")

    def is_special(self):
        """Return True for a Jack, Queen, King or Ace."""
        return self.value in self.SPECIAL_CARDS

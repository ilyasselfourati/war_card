"""Players in a game of War."""


class Player:
    """Represent a player and their personal deck of cards."""

    def __init__(self, name, deck, is_computer=False):
        self.name = name
        self._deck = deck
        self._is_computer = is_computer

    @property
    def is_computer(self):
        return self._is_computer

    @property
    def deck(self):
        return self._deck

    def has_empty_deck(self):
        return self.deck.size == 0

    def draw_card(self):
        """Draw a card, or return None if the player has no cards left."""
        return self.deck.draw()

    def add_card(self, card):
        self.deck.add(card)

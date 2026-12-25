"""Names and symbols for the four playing card suits."""


class Suit:
    """Represent a suit by its English name and symbol."""

    SYMBOLS = {"clubs": "♣", "diamonds": "♦", "hearts": "♥", "spades": "♠"}

    def __init__(self, description):
        """Accept a suit name in any letter case."""
        self._description = description
        self._symbol = self.SYMBOLS[description.lower()]

    @property
    def description(self):
        """Return the suit name as supplied by the caller."""
        return self._description

    @property
    def symbol(self):
        """Return the symbol for this suit."""
        return self._symbol

    def __str__(self):
        return f"{self.description.capitalize()} : {self.symbol}"

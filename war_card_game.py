"""Deal the cards and resolve battles in a game of War."""


class WarCardGame:
    """Run a two-player game with a standard 52-card deck."""

    PLAYER = 0
    COMPUTER = 1
    TIE = 2
    CARDS_PER_PLAYER = 26

    def __init__(self, player, computer, deck):
        self._player = player
        self._computer = computer
        self._deck = deck
        self.make_initial_decks()
        self._seen_positions = {self._position()}
        self._repeated_position = False

    def _position(self):
        """Only the order of ranks matters for future rounds."""
        return self._player.deck.ranks, self._computer.deck.ranks

    def make_initial_decks(self):
        """Shuffle the full deck and deal 26 cards to each player."""
        if self._deck.size != 2 * self.CARDS_PER_PLAYER:
            raise ValueError("The starting deck must contain 52 cards.")
        self._deck.shuffle()
        self.make_deck(self._player)
        self.make_deck(self._computer)

    def make_deck(self, character):
        for _ in range(self.CARDS_PER_PLAYER):
            character.add_card(self._deck.draw())

    def start_battle(self, cards_from_war=None):
        """Play a round and return its winner after resolving all ties."""
        result = self._game_result()
        if result is not None:
            return result

        print("\n== Let's start the battle! ==\n")
        player_card = self._player.draw_card()
        computer_card = self._computer.draw_card()

        print("Your card:")
        player_card.show()
        print("\nComputer's card:")
        computer_card.show()

        winner = self.get_round_winner(player_card, computer_card)
        cards_won = self.get_cards_won(
            player_card, computer_card, cards_from_war
        )

        if winner == self.TIE:
            print("\nIt's a tie!")
            winner = self._game_result()
            if winner is None:
                return self.start_war(cards_won)
            if winner == self.TIE:
                return self.TIE

        if winner == self.PLAYER:
            print("\nYou won this round!")
            self.add_cards_to_character(self._player, cards_won)
        else:
            print("\nThe computer won this round.")
            self.add_cards_to_character(self._computer, cards_won)

        # The same decks in the same order would repeat the same rounds.
        position = self._position()
        if position in self._seen_positions:
            self._repeated_position = True
            return self.TIE
        self._seen_positions.add(position)
        return winner

    def get_round_winner(self, player_card, computer_card):
        """Compare ranks only. Suits have no effect on the result."""
        if player_card.value > computer_card.value:
            return self.PLAYER
        if player_card.value < computer_card.value:
            return self.COMPUTER
        return self.TIE

    def get_cards_won(self, player_card, computer_card, previous_cards):
        """Include all cards from earlier ties in the same round."""
        return [player_card, computer_card] + (previous_cards or [])

    def add_cards_to_character(self, character, list_of_cards):
        for card in list_of_cards:
            character.add_card(card)

    def start_war(self, cards_from_battle):
        """Resolve a tie with up to three hidden cards per player."""
        # Both players must keep one card for the face-up battle.
        available = min(self._player.deck.size, self._computer.deck.size)
        hidden_count = min(3, available - 1)
        print(f"War! Each player hides {hidden_count} card(s).")

        player_cards = []
        computer_cards = []
        for _ in range(hidden_count):
            player_cards.append(self._player.draw_card())
            computer_cards.append(self._computer.draw_card())

        return self.start_battle(
            player_cards + computer_cards + cards_from_battle
        )

    def _game_result(self):
        """Return None if the game can continue."""
        if self._repeated_position:
            return self.TIE
        if self._player.has_empty_deck():
            if self._computer.has_empty_deck():
                return self.TIE
            return self.COMPUTER
        if self._computer.has_empty_deck():
            return self.PLAYER
        return None

    def check_game_over(self):
        """Announce the result if the game has ended."""
        result = self._game_result()
        if result is None:
            return False

        print("==============================")
        print("|          GAME OVER         |")
        print("==============================")
        if self._repeated_position:
            print("The decks are repeating. It's a draw!")
        elif result == self.TIE:
            print("Both players ran out of cards. It's a draw!")
        elif result == self.COMPUTER:
            print("Try again. The computer won.")
        else:
            print(f"Excellent. You won, {self._player.name}! Congratulations.")
        return True

    def print_stats(self):
        print("\n----")
        print(f"You have {self._player.deck.size} cards in your deck.")
        print(f"The computer has {self._computer.deck.size} cards left.")
        print("----")

    def print_welcome_message(self):
        print("==============================")
        print("|        WAR CARD GAME       |")
        print("==============================")

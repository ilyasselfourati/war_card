"""Regression tests for the deck and the rules of War."""

import unittest
from contextlib import redirect_stdout
from io import StringIO

from card import Card
from deck import Deck
from player import Player
from suit import Suit
from war_card_game import WarCardGame


class DeckTests(unittest.TestCase):
    def test_full_deck_has_52_distinct_cards(self):
        deck = Deck()
        self.assertEqual(deck.size, 52)
        cards = [deck.draw() for _ in range(52)]
        ranks_and_suits = {(c.value, c.suit.symbol) for c in cards}
        self.assertEqual(len(ranks_and_suits), 52)
        self.assertIsNone(deck.draw())

    def test_cannot_add_a_missing_card(self):
        deck = Deck(is_empty=True)
        with self.assertRaises(ValueError):
            deck.add(None)
        self.assertEqual(deck.size, 0)


class BattleTests(unittest.TestCase):
    def setUp(self):
        self.player = Player("Ilyass", Deck(is_empty=True))
        self.computer = Player("Computer", Deck(is_empty=True), True)
        self.game = WarCardGame(self.player, self.computer, Deck())
        self.output = StringIO()
        self.enterContext(redirect_stdout(self.output))

    def set_cards(self, player, ranks, suit):
        """Replace the random deal with cards in a known draw order."""
        while not player.has_empty_deck():
            player.draw_card()
        for rank in ranks:
            player.add_card(Card(Suit(suit), rank))

    def test_initial_deal(self):
        self.assertEqual(self.player.deck.size, 26)
        self.assertEqual(self.computer.deck.size, 26)
        self.assertFalse(self.game.check_game_over())

    def test_war_awards_all_ten_cards(self):
        self.set_cards(self.player, [7, 2, 3, 4, 14], "hearts")
        self.set_cards(self.computer, [7, 8, 9, 10, 13], "clubs")
        self.assertEqual(self.game.start_battle(), WarCardGame.PLAYER)
        self.assertEqual(self.player.deck.size, 10)
        self.assertTrue(self.game.check_game_over())

    def test_war_with_only_one_card_left_to_reveal(self):
        self.set_cards(self.player, [7, 13], "hearts")
        self.set_cards(self.computer, [7, 5, 6, 8, 9], "clubs")
        self.assertEqual(self.game.start_battle(), WarCardGame.PLAYER)
        self.assertEqual(self.player.deck.size, 4)
        self.assertEqual(self.computer.deck.size, 3)

    def test_tie_on_one_players_last_card(self):
        self.set_cards(self.player, [7], "hearts")
        self.set_cards(self.computer, [7, 5], "clubs")
        self.assertEqual(self.game.start_battle(), WarCardGame.COMPUTER)
        self.assertEqual(self.computer.deck.size, 3)
        self.assertTrue(self.game.check_game_over())

    def test_repeated_ties_can_end_in_a_draw(self):
        self.set_cards(self.player, [7, 8], "hearts")
        self.set_cards(self.computer, [7, 8], "clubs")
        self.assertEqual(self.game.start_battle(), WarCardGame.TIE)
        self.assertTrue(self.game.check_game_over())
        self.assertIn("It's a draw!", self.output.getvalue())

    def test_repeating_decks_end_the_game(self):
        self.set_cards(self.player, [10, 2], "hearts")
        self.set_cards(self.computer, [3, 9], "clubs")
        for _ in range(6):
            self.game.start_battle()
            if self.game.check_game_over():
                break
        self.assertIn("The decks are repeating", self.output.getvalue())

"""Play War against the computer in the terminal."""

from deck import Deck
from player import Player
from war_card_game import WarCardGame


def main():
    """Play until the game ends or the user quits."""
    player = Player("Ilyass", Deck(is_empty=True))
    computer = Player("Computer", Deck(is_empty=True), is_computer=True)
    game = WarCardGame(player, computer, Deck())
    game.print_welcome_message()

    while True:
        game.start_battle()
        game.print_stats()
        if game.check_game_over():
            break

        answer = input("\nPress Enter for the next round or X to stop. ")
        if answer.strip().lower() == "x":
            break


if __name__ == "__main__":
    main()

from src.ui import UI
from src.constants import Difficulty
from src.engine import Game


def main():
    game = Game(Difficulty.BEGINNER)
    ui = UI()
    ui.play_game(game)


if __name__ == "__main__":
    main()

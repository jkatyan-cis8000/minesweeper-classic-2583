from src.engine import Game
from src.constants import DIFFICULTY_CONFIGS, CELL_SYMBOLS


class UI:
    def __init__(self):
        pass

    def render(self, board, game_state) -> None:
        cols = board.cols
        rows = board.rows

        print("  " + " ".join(str(i) for i in range(cols)))

        for r in range(rows):
            row_display = [str(r)]
            for c in range(cols):
                cell = board.grid[r][c]
                if cell.is_revealed:
                    if cell.neighbor_mine_count == 0:
                        row_display.append(" ")
                    else:
                        row_display.append(str(cell.neighbor_mine_count))
                elif cell.is_flagged:
                    row_display.append(CELL_SYMBOLS["flag"])
                else:
                    row_display.append(CELL_SYMBOLS["unknown"])
            print(" ".join(row_display))

        print()

    def display_message(self, msg) -> None:
        print(msg)

    def get_user_input(self) -> tuple[str, int, int]:
        user_input = input("Enter command (reveal <row> <col> or flag <row> <col>): ")
        parts = user_input.strip().split()
        if len(parts) != 3:
            raise ValueError("Invalid input format")
        action = parts[0]
        row = int(parts[1])
        col = int(parts[2])
        return (action, row, col)

    def play_game(self, game) -> None:
        while not game.is_game_over():
            self.render(game.board, game.game_state)
            action, row, col = self.get_user_input()
            try:
                if action == "reveal":
                    game.reveal_cell(row, col)
                elif action == "flag":
                    game.flag_cell(row, col)
            except (ValueError, IndexError):
                self.display_message("Invalid input")

        self.render(game.board, game.game_state)

        if game.is_win():
            self.display_message("You win!")
        else:
            self.display_message("You lose!")

from src.constants import Difficulty, DIFFICULTY_CONFIGS
from src.models import GameState, Board, Cell


class Game:
    def __init__(self, difficulty: Difficulty):
        config = DIFFICULTY_CONFIGS[difficulty]
        self.difficulty = difficulty
        self.board = Board(config["rows"], config["cols"])
        self.game_state = GameState.PLAYING
        self.first_move = True
        self.mines_remaining = config["mines"]
        self.total_mines = config["mines"]

    def reveal_cell(self, row: int, col: int) -> tuple[bool, list[tuple[int, int]]]:
        if self.game_state != GameState.PLAYING:
            return False, []

        if self.first_move:
            self.board.place_mines(row, col, self.total_mines)
            self.first_move = False

        hit_mine, revealed_cells = self.board.reveal(row, col)

        if hit_mine:
            self.game_state = GameState.LOST
        elif self.board.check_win():
            self.game_state = GameState.WON

        return hit_mine, revealed_cells

    def flag_cell(self, row: int, col: int) -> None:
        if self.game_state != GameState.PLAYING:
            return

        cell = self.board.grid[row][col]
        was_flagged = cell.is_flagged
        self.board.flag(row, col)
        if not was_flagged and cell.is_flagged:
            self.mines_remaining -= 1
        elif was_flagged and not cell.is_flagged:
            self.mines_remaining += 1

    def is_game_over(self) -> bool:
        return self.game_state in (GameState.WON, GameState.LOST)

    def is_win(self) -> bool:
        return self.game_state == GameState.WON

    def get_mine_count(self) -> int:
        return self.total_mines

    def get_flag_count(self) -> int:
        return self.board.flagged_count

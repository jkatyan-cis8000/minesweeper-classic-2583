from enum import Enum
from dataclasses import dataclass
import random


class GameState(Enum):
    PLAYING = "playing"
    WON = "won"
    LOST = "lost"


@dataclass
class Cell:
    row: int
    col: int
    is_mine: bool = False
    is_revealed: bool = False
    is_flagged: bool = False
    neighbor_mine_count: int = 0


class Board:
    def __init__(self, rows: int, cols: int):
        self.rows = rows
        self.cols = cols
        self.grid = [
            [Cell(row=row, col=col) for col in range(cols)]
            for row in range(rows)
        ]
        self.total_mines = 0
        self.flagged_count = 0

    def is_valid(self, row: int, col: int) -> bool:
        return 0 <= row < self.rows and 0 <= col < self.cols

    def get_neighbors(self, row: int, col: int) -> list[tuple[int, int]]:
        neighbors = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                new_row, new_col = row + dr, col + dc
                if self.is_valid(new_row, new_col):
                    neighbors.append((new_row, new_col))
        return neighbors

    def place_mines(self, safe_row: int, safe_col: int, mine_count: int) -> None:
        self.total_mines = mine_count
        safe_cells = {(safe_row, safe_col)}
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                new_row, new_col = safe_row + dr, safe_col + dc
                if self.is_valid(new_row, new_col):
                    safe_cells.add((new_row, new_col))

        mines_placed = 0
        while mines_placed < mine_count:
            row = random.randint(0, self.rows - 1)
            col = random.randint(0, self.cols - 1)
            if (row, col) not in safe_cells and not self.grid[row][col].is_mine:
                self.grid[row][col].is_mine = True
                mines_placed += 1

        for r in range(self.rows):
            for c in range(self.cols):
                if not self.grid[r][c].is_mine:
                    neighbors = self.get_neighbors(r, c)
                    self.grid[r][c].neighbor_mine_count = sum(
                        1 for nr, nc in neighbors if self.grid[nr][nc].is_mine
                    )

    def reveal(self, row: int, col: int) -> tuple[bool, list[tuple[int, int]]]:
        if not self.is_valid(row, col) or self.grid[row][col].is_revealed:
            return False, []

        hit_mine = False
        revealed_cells = []

        def reveal_recursive(r: int, c: int):
            nonlocal hit_mine
            cell = self.grid[r][c]
            if cell.is_revealed or cell.is_flagged:
                return

            cell.is_revealed = True
            revealed_cells.append((r, c))

            if cell.is_mine:
                hit_mine = True
                return

            if cell.neighbor_mine_count == 0:
                for nr, nc in self.get_neighbors(r, c):
                    reveal_recursive(nr, nc)

        reveal_recursive(row, col)
        return hit_mine, revealed_cells

    def flag(self, row: int, col: int) -> None:
        if not self.is_valid(row, col) or self.grid[row][col].is_revealed:
            return

        cell = self.grid[row][col]
        if cell.is_flagged:
            cell.is_flagged = False
            self.flagged_count -= 1
        else:
            cell.is_flagged = True
            self.flagged_count += 1

    def check_win(self) -> bool:
        for row in range(self.rows):
            for col in range(self.cols):
                cell = self.grid[row][col]
                if not cell.is_mine and not cell.is_revealed:
                    return False
        return True

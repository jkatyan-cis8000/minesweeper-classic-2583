# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- src/constants.py: Game configuration (grid sizes, mine counts per difficulty)
- src/models.py: Core data models (Cell, Board, GameState)
- src/engine.py: Core game logic (mine placement, reveal algorithm, win/loss detection)
- src/ui.py: Terminal UI (board rendering, user input handling, game loop)

## Interfaces

### models.py
- `Cell`: dataclass with fields (row, col, is_mine, is_revealed, is_flagged, neighbor_mine_count)
- `Board`: class with grid (2D list of Cell), rows, cols, total_mines
  - Methods: `is_valid(row, col) -> bool`, `place_mines(safe_row, safe_col) -> None`, `reveal(row, col) -> tuple[bool, list[tuple[int, int]]]`, `flag(row, col) -> None`, `check_win() -> bool`
- `GameState`: enum (PLAYING, WON, LOST)
- `Difficulty`: enum (BEGINNER, INTERMEDIATE, EXPERT)

### engine.py
- `Game`: class managing game state
  - Methods: `__init__(difficulty)`, `reveal_cell(row, col) -> tuple[bool, list[tuple[int, int]]]`, `flag_cell(row, col) -> None`, `is_game_over() -> bool`, `is_win() -> bool`, `get_mine_count() -> int`, `get_flag_count() -> int`

### ui.py
- `UI`: class for terminal interaction
  - Methods: `render(board, game_state) -> None`, `get_user_input() -> tuple[str, int, int]`, `display_message(msg) -> None`, `play_game(game) -> None`

### constants.py
- Difficulty configurations:
  - BEGINNER: 9x9, 10 mines
  - INTERMEDIATE: 16x16, 40 mines
  - EXPERT: 16x30, 99 mines
- Cell display symbols: '✓' revealed, '✗' flag, '?' unknown, '*' mine

## Shared Data Structures

### Cell State
```python
@dataclass
class Cell:
    row: int
    col: int
    is_mine: bool = False
    is_revealed: bool = False
    is_flagged: bool = False
    neighbor_mine_count: int = 0
```

### Board State
- 2D grid of Cell objects
- Track total_mines placed
- Track flagged cells count

### Game State
- Current difficulty
- Board instance
- Game status (PLAYING, WON, LOST)
- First move tracking (for safe reveal)

## External Dependencies

- Python standard library only: `enum`, `dataclasses`, `random`, `sys`

from enum import Enum


class Difficulty(Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    EXPERT = "expert"


DIFFICULTY_CONFIGS = {
    Difficulty.BEGINNER: {"rows": 9, "cols": 9, "mines": 10},
    Difficulty.INTERMEDIATE: {"rows": 16, "cols": 16, "mines": 40},
    Difficulty.EXPERT: {"rows": 16, "cols": 30, "mines": 99},
}

CELL_SYMBOLS = {
    "revealed": "✓",
    "flag": "✗",
    "unknown": "?",
    "mine": "*",
}

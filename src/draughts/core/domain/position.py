from dataclasses import dataclass

@dataclass(frozen=True)
class Position:
    """
    Represent a square on the 8x8 draughts board.
    Rows and columns are zero-indexed
    """
    row: int
    column: int

    def is_valid(self) -> bool:
        """Return True if this position lies within the board."""
        return 0 <= self.row < 8 and 0 <= self.column < 8
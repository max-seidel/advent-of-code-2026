from __future__ import annotations
import sys

from collections.abc import Callable, Iterator
from typing import Literal, overload
sys.path.append("..")
from lib.vector import Vector2

EdgeMode = Literal["none", "extend", "wrap"]


class Grid[T]:
    def __init__(self, grid: list[list[T]]) -> None:
        self.grid: list[list[T]] = grid
        self.rows: int = len(grid)
        self.cols: int = len(grid[0]) if self.rows > 0 else 0

    @classmethod
    def string_to_grid(cls, string: str, padding: str = " ") -> Grid[str]:
        grid = Grid([list(line) for line in string.strip().splitlines() if line.strip()])
        grid.pad(padding)
        return grid

    def positions(self) -> Iterator[Vector2]:
        """
        Returns a lazy iterator over all positions in the grid (row-major order).
        """
        return (Vector2(x, y) for y in range(self.rows) for x in range(self.cols))

    def __iter__(self) -> Iterator[T]:
        """
        Returns a lazy iterator over all cell values in the grid (row-major order).
        """
        for row in self.grid:
            yield from row

    def get_positions(self, match: Callable[[T], bool]) -> list[Vector2]:
        return [pos for pos in self.positions() if match(self[pos])]

    def has_value(self, value: T) -> bool:
        return any(cell == value for cell in self)

    def has_value_at(self, position: Vector2) -> bool:
        if 0 <= position.y < self.rows and 0 <= position.x < self.cols:
            return True
        return False

    def get_value_at(self, position: Vector2) -> T:
        if 0 <= position.y < self.rows and 0 <= position.x < self.cols:
            return self.grid[int(position.y)][int(position.x)]
        raise IndexError("Position out of bounds of the grid.")

    def __getitem__(self, position: Vector2) -> T:
        return self.get_value_at(position)

    def set_value_at(self, position: Vector2, value: T) -> None:
        if 0 <= position.y < self.rows and 0 <= position.x < self.cols:
            self.grid[int(position.y)][int(position.x)] = value
        else:
            raise IndexError("Position out of bounds of the grid.")

    def __setitem__(self, position: Vector2, value: T) -> None:
        self.set_value_at(position, value)

    def _resolve_coord(self, x: int, y: int, edge_mode: EdgeMode) -> Vector2 | None:
        if 0 <= x < self.cols and 0 <= y < self.rows:
            return Vector2(x, y)

        match edge_mode:
            case "none":
                return None
            case "extend":
                clamped_x = max(0, min(self.cols - 1, x))
                clamped_y = max(0, min(self.rows - 1, y))
                return Vector2(clamped_x, clamped_y)
            case "wrap":
                return Vector2(x % self.cols, y % self.rows)
            case _:
                raise ValueError(f"Unsupported edge_mode: {edge_mode!r}")

    def map(self, func: Callable[[T], T]) -> Grid[T]:
        """
        Returns a new Grid with the function applied to each cell value.
        """
        return Grid([[func(cell) for cell in row] for row in self.grid])

    def pad(self, padding: T) -> None:
        """
        Pads the grid with the specified padding value to make it rectangular.
        """
        max_cols = max(len(row) for row in self.grid)
        for row in self.grid:
            row.extend([padding] * (max_cols - len(row)))
        self.cols = max_cols

    @overload
    def coordinate_windows(
        self, width: int, height: int, edge_mode: Literal["extend", "wrap"]
    ) -> Iterator[Grid[Vector2]]: ...

    @overload
    def coordinate_windows(
        self, width: int, height: int, edge_mode: Literal["none"] = "none"
    ) -> Iterator[Grid[Vector2 | None]]: ...

    def coordinate_windows(
        self, width: int, height: int, edge_mode: EdgeMode = "none"
    ) -> Iterator[Grid[Vector2 | None]] | Iterator[Grid[Vector2]]:
        """
        Yields a Grid of coordinates of size (width x height) centered around
        each cell in the grid.

        Args:
            width: Number of columns in each window (x-axis).
            height: Number of rows in each window (y-axis).
            edge_mode: How out-of-bounds coordinates are handled:
                - "none": Out-of-bounds entries are set to None.
                - "extend": Clamps coordinates to the nearest grid edge.
                - "wrap": Wraps coordinates modulo grid dimensions.
        """
        if width <= 0 or height <= 0:
            raise ValueError("Window width and height must be positive integers.")
        if self.rows == 0 or self.cols == 0:
            return

        start_dx = -(width // 2)
        start_dy = -(height // 2)
        dx_offsets = range(start_dx, start_dx + width)
        dy_offsets = range(start_dy, start_dy + height)

        for center in self.positions():
            cx, cy = int(center.x), int(center.y)
            window_rows: list[list[Vector2 | None]] = [
                [self._resolve_coord(cx + dx, cy + dy, edge_mode) for dx in dx_offsets]
                for dy in dy_offsets
            ]
            yield Grid(window_rows)
    
    def __repr__(self) -> str:
        return f"Grid(rows={self.rows}, cols={self.cols})"

    def __str__(self) -> str:
        return "\n".join("".join(str(cell) for cell in row) for row in self.grid)
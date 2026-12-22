"""Finding the area (cell count) of the largest connected island
in a binary grid, where land cells (`1`) are connected
horizontally or vertically, built from scratch via depth-first
search - each unvisited land cell found is the starting point of
a flood-fill that measures its whole island at once, so every
island is measured exactly once no matter where in it the scan
happens to first encounter it."""

from __future__ import annotations

__all__ = ["max_island_area"]


def max_island_area(grid: list[list[int]]) -> int:
    """Returns the area of the largest island in `grid`, where an
    island is a maximal group of `1` cells connected horizontally
    or vertically (not diagonally). Returns `0` if the grid
    contains no land at all.

    A `visited` set tracks every cell already counted as part of
    some island, so the scan over every cell in the grid never
    measures the same island twice - once a land cell is visited,
    depth-first search from it marks its entire connected
    component visited in one pass, immediately adding its full
    area to `visited` before the outer scan ever reaches any of
    those cells again.
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited: set[tuple[int, int]] = set()

    def flood_fill_area(row: int, col: int) -> int:
        if (
            row < 0
            or row >= rows
            or col < 0
            or col >= cols
            or grid[row][col] == 0
            or (row, col) in visited
        ):
            return 0

        visited.add((row, col))

        return 1 + (
            flood_fill_area(row + 1, col)
            + flood_fill_area(row - 1, col)
            + flood_fill_area(row, col + 1)
            + flood_fill_area(row, col - 1)
        )

    largest_area = 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 1 and (row, col) not in visited:
                largest_area = max(largest_area, flood_fill_area(row, col))

    return largest_area

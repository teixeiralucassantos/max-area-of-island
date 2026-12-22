import random
from collections import deque

from max_area_of_island import max_island_area


def _brute_force_bfs(grid):
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited = set()

    def bfs(start_row, start_col):
        queue = deque([(start_row, start_col)])
        visited.add((start_row, start_col))
        area = 0
        while queue:
            row, col = queue.popleft()
            area += 1
            for delta_row, delta_col in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                new_row, new_col = row + delta_row, col + delta_col
                if (
                    0 <= new_row < rows
                    and 0 <= new_col < cols
                    and grid[new_row][new_col] == 1
                    and (new_row, new_col) not in visited
                ):
                    visited.add((new_row, new_col))
                    queue.append((new_row, new_col))
        return area

    best = 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 1 and (row, col) not in visited:
                best = max(best, bfs(row, col))

    return best


class TestMaxIslandArea:
    def test_a_classic_multi_island_grid(self):
        grid = [
            [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
            [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
            [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
        ]
        assert max_island_area(grid) == 6

    def test_a_grid_with_no_land_at_all(self):
        assert max_island_area([[0, 0, 0], [0, 0, 0]]) == 0

    def test_an_empty_grid(self):
        assert max_island_area([]) == 0

    def test_a_single_land_cell(self):
        assert max_island_area([[1]]) == 1

    def test_the_whole_grid_is_one_island(self):
        assert max_island_area([[1, 1], [1, 1]]) == 4

    def test_diagonal_land_cells_are_not_connected(self):
        """Only horizontal and vertical adjacency counts - two
        diagonally touching land cells belong to separate
        islands."""
        assert max_island_area([[1, 0], [0, 1]]) == 1


class TestRandomStressAgainstBfsReference:
    def test_many_random_grids_match_an_independent_bfs_search(self):
        """The core correctness property: the recursive DFS-based
        flood fill must find exactly the same largest island area
        as an independent BFS-based flood fill, across many
        random grid shapes and land/water patterns."""
        rng = random.Random(1)
        for _ in range(150):
            rows = rng.randint(0, 6)
            cols = rng.randint(0, 6) if rows else 0
            grid = [[rng.choice([0, 1]) for _ in range(cols)] for _ in range(rows)]
            assert max_island_area(grid) == _brute_force_bfs(grid)

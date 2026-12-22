# max-area-of-island

Finding the area (cell count) of the largest connected island in a
binary grid, built entirely from scratch via depth-first search.

## Decisions worth knowing

- **Each unvisited land cell encountered during the outer scan is
  the starting point of a flood fill that measures its entire
  island in one recursive pass** - every connected `1` cell
  reachable via horizontal or vertical moves is marked visited
  before the outer scan ever reaches any of those cells again, so
  no island is ever measured more than once.
- **Only horizontal and vertical adjacency counts, not diagonal**
  - two land cells touching only at a corner belong to two
  separate islands, matching the classic problem's own convention.
- **A `visited` set, shared across the whole scan, both prevents
  re-measuring an island and acts as the recursion's base case** -
  the flood fill returns `0` immediately for any cell that is out
  of bounds, water, or already visited, so the recursive sum
  naturally terminates at an island's true boundary.

## Usage

```python
from max_area_of_island import max_island_area

max_island_area([[0, 0, 1], [1, 1, 0], [1, 0, 0]])  # 3
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a satellite-imagery-
landmass-measuring scenario, a classic multi-island grid,
degenerate cases (no land, an empty grid, a single cell), a
diagonal-adjacency case, and 150 random grid shapes and
land/water patterns matched against an independent BFS-based
flood-fill reference.

- `test_many_random_grids_match_an_independent_bfs_search` is the
  strongest available correctness check - confirming the recursive
  DFS-based flood fill finds exactly the same largest island area
  as an independent BFS-based flood fill, across many random
  grids.

## Known limitations

- Uses recursion for the flood fill, so a very large single island
  (on the order of Python's default recursion limit, roughly 1000
  cells deep along any connected path) could raise a
  `RecursionError`; an iterative stack-based flood fill would avoid
  this at the cost of slightly more code.
- Only returns the *area* of the largest island, not its location
  or shape; a caller wanting the actual cells would need to
  additionally collect them during the flood fill.

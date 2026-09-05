
# ---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):
    """Return the number of live cells adjacent to ``grid[row][col]``.

    Cells outside the edge of the grid are ignored.  The cell at ``row, col``
    is not its own neighbour.
    """
    alive_count = 0
    rows = len(grid)
    cols = len(grid[0]) if rows else 0

    # Check the 3 x 3 square around the cell, skipping the cell itself.
    for row_offset in (-1, 0, 1):
        for col_offset in (-1, 0, 1):
            if row_offset == 0 and col_offset == 0:
                continue

            neighbor_row = row + row_offset
            neighbor_col = col + col_offset

            # A neighbour only counts when it is still inside the board.
            if 0 <= neighbor_row < rows and 0 <= neighbor_col < cols:
                if grid[neighbor_row][neighbor_col] == 1:
                    alive_count += 1

    return alive_count


# ---------------------------- TASK 2 ----------------------------
def compute_next_generation(grid):
    """Return a new grid after applying Conway's Game of Life rules."""
    rows = len(grid)
    cols = len(grid[0]) if rows else 0

    # Keep this separate from ``grid`` so every decision uses the same
    # generation's cell states.
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for row in range(rows):
        for col in range(cols):
            neighbors = count_neighbors(grid, row, col)

            if grid[row][col] == 1:
                # Live cells survive only with two or three live neighbours.
                next_grid[row][col] = 1 if neighbors in (2, 3) else 0
            else:
                # A dead cell is born when it has exactly three neighbours.
                next_grid[row][col] = 1 if neighbors == 3 else 0

    return next_grid

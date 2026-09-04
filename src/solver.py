# ---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):
    """
    Counts the number of alive neighbors for a specific cell in the grid.
    A cell can have up to 8 neighbors (horizontal, vertical, and diagonal).

    Args:
        grid (list of lists): The current 2D state of the game.
        row (int): The row index of the cell.
        col (int): The column index of the cell.

    Returns:
        int: The total number of alive neighbors (0 to 8).
    """

    alive_count = 0

    # TODO: Implement your neighbor-counting logic here!

    for ri in [-1, 0, 1]:
        for ci in [-1, 0, 1]:
            if ri == ci == 0:
                continue
            else:
                new_row = row + ri
                new_col = col + ci
                if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]):
                    if grid[new_row][new_col] == 1:
                        alive_count += 1

    return alive_count


# ---------------------------- TASK 2 ----------------------------
def compute_next_generation(grid):
    """
    Generates the next state of the grid based on Conway's rules.

    Args:
        grid (list of lists): The current 2D state of the game.

    Returns:
        list of lists: A BRAND NEW 2D grid representing the next generation.

    Note:
        - Do NOT modify the original `grid` directly while iterating through it.
          You must create a new grid to store the updated states, otherwise
          your changes will mess up the neighbor counts for subsequent cells!
    """

    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    # Create a new blank grid of the same size, filled with 0s (dead cells)
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    # TODO: Iterate through every cell in the `grid`.
    # TODO: Use your `count_neighbors` function to find out how many neighbors it has.
    # TODO: Apply the 4 Rules of Life to determine if it should be 1 (alive) or 0 (dead) in `next_grid`.

    for r in range(rows):
        for c in range(cols):
            count = count_neighbors(grid, r, c)
            if grid[r][c] == 1 and 0 < count < 2:
                next_grid[r][c] = 0
            if grid[r][c] == 1 and (count == 2 or count == 3):
                next_grid[r][c] = 1
            if grid[r][c] == 1 and count > 3:
                next_grid[r][c] = 0
            if grid[r][c] == 0 and count == 3:
                next_grid[r][c] = 1

    return next_grid
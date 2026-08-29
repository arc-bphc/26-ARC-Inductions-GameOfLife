#---------------------------- TASK 1 ----------------------------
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
    # Went for a iterative column-row approach - nothing to fancy or anything
    i = 0
    j = 0

    for j in range(-1, 2, 1):
        for i in range(-1, 2, 1):
            if 0 <= row + i < len(grid) and 0 <= col + j < len(grid[0]) and grid[row + i][col + j] == 1:
                alive_count += 1
            else:
                alive_count += 0

    if grid[row][col] == 1:
        alive_count -= 1

    return alive_count

#---------------------------- TASK 2 ----------------------------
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
    # TODO: Apply the 4 Rules of Life to determine if it should be 1 (alive) or 0 (dead) in `next_grid`
    # Same as above - for selection, wrote 2 separate loops for dead and alive cells for cleanliness
    r = 0
    c = 0
    for r in range(0, rows , 1):
        for c in range(0, cols , 1):
            neighbours = count_neighbors(grid, r, c)
            if  grid[r][c] == 1 and 2 <= neighbours <= 3 :
                next_grid[r][c] = 1
            elif grid[r][c] == 0 and neighbours == 3:
                next_grid[r][c] = 1
            else:
                next_grid[r][c] = 0

    return next_grid

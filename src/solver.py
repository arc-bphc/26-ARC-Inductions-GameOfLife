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
    
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    for delta_row in [-1, 0, 1]:
        for delta_col in [-1, 0, 1]:
            if delta_row == 0 and delta_col == 0:
                continue

            neighbor_row = row + delta_row
            neighbor_col = col + delta_col

            if 0 <= neighbor_row < rows and 0 <= neighbor_col < cols:
                alive_count += grid[neighbor_row][neighbor_col]

    return alive_count

#---------------------------- TASK 2 ----------------------------
def compute_next_generation(grid):
    """
    Generates the next state of the grid based on Conway's rules.
    
    Args:
        grid (list of lists): The current 2D state of the game.
        
    Returns:
        list of lists: A BRAND NEW 2D grid representing the next generation.
    """
    
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for row in range(rows):
        for col in range(cols):
            alive_neighbors = count_neighbors(grid, row, col)
            is_alive = grid[row][col] == 1

            if is_alive and alive_neighbors < 2:
                next_grid[row][col] = 0
            elif is_alive and alive_neighbors in (2, 3):
                next_grid[row][col] = 1
            elif is_alive and alive_neighbors > 3:
                next_grid[row][col] = 0
            elif not is_alive and alive_neighbors == 3:
                next_grid[row][col] = 1
            else:
                next_grid[row][col] = grid[row][col]

    return next_grid
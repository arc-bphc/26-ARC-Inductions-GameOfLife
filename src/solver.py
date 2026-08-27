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
    total_rows = len(grid)
    total_cols = len(grid[0]) if total_rows > 0 else 0
    alive_count = 0
    
    for drow in [-1, 0, 1]:
        for dcol in [-1, 0, 1]:
            if drow == 0 and dcol == 0:
                continue
            neighbor_row = row + drow
            neighbor_col = col + dcol

            if 0 <= neighbor_row < total_rows and 0 <= neighbor_col < total_cols:
                if grid[neighbor_row][neighbor_col] == 1:
                    alive_count += 1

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
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for r in range(rows):
        for c in range(cols):
            count = count_neighbors(grid, r, c)
            current = grid[r][c]

            if current == 1:
                if count == 2 or count == 3:
                    next_grid[r][c] = 1
                else:
                    next_grid[r][c] = 0
            elif current == 0:
                if count == 3:
                    next_grid[r][c] = 1
                else:
                    next_grid[r][c] = 0

    # Create a new blank grid of the same size, filled with 0s (dead cells)
    
    return next_grid
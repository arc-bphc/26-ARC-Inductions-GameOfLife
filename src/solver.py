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
    
    for r in (rows -1, rows+2):
        for c in (col-1, col+2):
            # Skip the cell itself
            if r == 0 and c == 0:
                continue
            
            
            
            # Make sure the neighbor is inside the grid bounds
            if 0 <= r < rows and 0 <= c < cols:
                alive_count += grid[r][c]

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
    
    for row in range(rows):
        for col in range(cols):
            neighbors = count_neighbors(grid, row, col)
            is_alive = grid[row][col] == 1
            
            if is_alive:
                # Rules 1, 2, 3: survival only with 2 or 3 live neighbors
                if neighbors == 2 or neighbors == 3:
                    next_grid[row][col] = 1
                else:
                    next_grid[row][col] = 0
            else:
                # Rule 4: reproduction with exactly 3 live neighbors
                if neighbors == 3:
                    next_grid[row][col] = 1
                else:
                    next_grid[row][col] = 0

    return next_grid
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
    for i in range(row-1,row+2):
        for j in range(col-1,col+2):
            # To check if the neighbor is within the grid bounds
            if (0 <= i < len(grid)) and (0 <= j < len(grid[0])):
                # To skip counting the cell itself
                if (i, j) != (row, col):
                    if grid[i][j] == 1:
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
    
    # Create a new blank grid of the same size, filled with 0s (dead cells)
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for i in range(rows):
        for j in range(cols):
            alive_neighbors = count_neighbors(grid, i, j)
            if grid[i][j] == 1:  # Current cell is alive
                if alive_neighbors < 2 or alive_neighbors > 3:
                    next_grid[i][j] = 0  # Cell dies
                else:
                    next_grid[i][j] = 1  # Cell stays alive
            else:  # Current cell is dead
                if alive_neighbors == 3:
                    next_grid[i][j] = 1  # Cell becomes alive
                else:
                    next_grid[i][j] = 0  # Cell stays dead

    return next_grid

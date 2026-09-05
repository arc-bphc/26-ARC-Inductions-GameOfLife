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

    # To Check all 8 surrounding positions
    for r in [-1, 0, 1]:
        for c in [-1, 0, 1]:

            # To not count the cell itself
            if r == 0 and c == 0:
                continue

            new_row = row + r
            new_col = col + c

            # To make sure the neighbor is inside the grid
            if 0 <= new_row < rows and 0 <= new_col < cols:
                alive_count += grid[new_row][new_col]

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
    
    # Go through every cell
    for row in range(rows):
        for col in range(cols):

            # Count its alive neighbors
            neighbors = count_neighbors(grid, row, col)

            # Current cell is alive
            if grid[row][col] == 1:

                # Survival: 2 or 3 neighbors
                if neighbors == 2 or neighbors == 3:
                    next_grid[row][col] = 1

                # Otherwise it dies
                else:
                    next_grid[row][col] = 0

            # Current cell is dead
            else:

                # Reproduction: exactly 3 neighbors
                if neighbors == 3:
                    next_grid[row][col] = 1

                else:
                    next_grid[row][col] = 0

    return next_grid
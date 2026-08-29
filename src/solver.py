#---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):
    alive_count = 0

    rows = len(grid)
    cols = len(grid[0])

    for i in range(row - 1, row + 2):
        for j in range(col - 1, col + 2):

            # Skip the cell itself
            if i == row and j == col:
                continue

            # Check boundaries
            if 0 <= i < rows and 0 <= j < cols:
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
    
    for row in range(rows):
        for col in range(cols):

         neighbors = count_neighbors(grid, row, col)

        # Apply Conway's Game of Life rules
        if grid[row][col] == 1:
            # A live cell survives with 2 or 3 neighbors
            if neighbors == 2 or neighbors == 3:
                next_grid[row][col] = 1
        else:
            # A dead cell becomes alive with exactly 3 neighbors
            if neighbors == 3:
                next_grid[row][col] = 1

    return next_grid
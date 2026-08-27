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

    # Offsets to check the neighbours, for ex. if coordinate is i, j. We need to check (i+1, j+1), (i+1, j), (i-1, j), etc.
    offsets = [
        [-1, -1],
        [-1, 0],
        [0, -1],
        [1, 1],
        [1, 0],
        [0, 1],
        [-1, 1],
        [1, -1]
    ]

    # Number of rows and columns in grid
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    # Iterating through the offsets
    for x, y in offsets:
        # Continues only if row+x and col+y fall in the range of grid, ie [0, rows) and [0, cols) respectively
        # This prevents underflow error in corner and edge cases
        if ((0 <= row + x < rows) and (0 <= col + y < cols)):
            if(grid[row + x][col + y] == 1):
                alive_count+=1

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
    # TODO: Apply the 4 Rules of Life to determine if it should be 1 (alive) or 0 (dead) in `next_grid`.

    for row in range(rows):
        for col in range(cols):
            alive_count = count_neighbors(grid, row, col)
            if(grid[row][col] == 1):
                # If cell is alive
                if(alive_count < 2 or alive_count > 3):
                    # Handles underpopulation and overpopulation
                    next_grid[row][col] = 0
                else:
                    # Healthy cell if there are 2 or 3 alive neighbours
                    next_grid[row][col] = 1
            else:
                # If cell is dead
                if(alive_count == 3):
                    # Dead cell with 3 neighbours results in the cell becoming alive
                    next_grid[row][col] = 1
                else:
                    # Otherwise cell stays dead
                    next_grid[row][col] = 0

    return next_grid
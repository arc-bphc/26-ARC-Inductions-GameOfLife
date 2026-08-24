"""
Decided to treat the grid as a torus and do wrap around the board
"""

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

    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    alive_count = 0

    for i in range(3):
        for j in range(3):
            
            if i != 1 or j != 1:
                x = row + i -1
                y = col + j -1

                # For the Torus Logic
                if x == -1:
                    x = rows-1
                elif x == rows:
                    x = 0
                if y == -1:
                    y = cols - 1
                elif y == cols:
                    y = 0

                alive_count += grid[x][y]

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
            alive_count = count_neighbors(grid,row,col)
            if grid[row][col] == 1:
                if alive_count < 2:
                # Underpoulated
                    pass
                elif alive_count >3:
                    # Overpopulated
                    pass
                else:
                    # Survival
                    next_grid[row][col] = 1
                
            else:
                if alive_count == 3: 
                    # Reproduce
                    next_grid[row][col] = 1
            

    return next_grid
#---------------------------- TASK 1 ----------------------------
import numpy as np
def count_neighbors(grid, row, col):
    """
    Counts the number of alive neighbors for a specific cell in the grid using zero padding slicing
    """
    grid_np = np.array(grid)

    """ add dummy neighbours around the border"""
    padded = np.pad(grid_np, pad_width=1,mode='cosntant',constant_value=0)

    """ extract 3x3 matrix around the cell [r][c]"""

    sub_n= padded[row:row+3, col:col+3]
    return int(np.sum(sub_n) - grid[row][col])
def new_grid(grid):
    """ computes new grid after death and survival"""
    grid_np = np.array(grid)
    row,col = grid_np.shape
    next_grid = np.zeros((row,col), dtype=int)

    for r in range(row):
        for r in range(row):
            for c in range(col):
                p = grid_np[r][c]
                live_n = count_neighbors(grid,r,c)

                 #transtition logic
                 
            



    """"
    Args:
        grid (list of lists): The current 2D state of the game.
        row (int): The row index of the cell.
        col (int): The column index of the cell.
        
    Returns:
        int: The total number of alive neighbors (0 to 8).
    """
    
    alive_count = 0
    
    # TODO: Implement your neighbor-counting logic here!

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

    return next_grid
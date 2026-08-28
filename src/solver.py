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
    # TODO: Implement your neighbor-counting logic here!
    #start iterating through the grid
    if(check(row-1,col-1, rows, cols) == 1):
        """TODO"""
        #check() returns 1 means cell is in range
        #check if cell is alive or dead
        if grid[row-1][col-1] == 1:
            alive_count += 1
        #alive = '██'
        #dead = '··'
        #if alive then alive_count += 1

    if(check(row-1,col, rows, cols) == 1):
        """TODO"""
        if grid[row-1][col] == 1:
            alive_count += 1
    if(check(row-1,col+1, rows, cols) == 1):
        """TODO"""
        if grid[row-1][col+1] == 1:
            alive_count += 1
    if(check(row,col-1, rows, cols) == 1):
        """TODO"""
        if grid[row][col-1] == 1:
            alive_count += 1
    if(check(row,col+1, rows, cols) == 1):
        """TODO"""
        if grid[row][col+1] == 1:
            alive_count += 1
    if(check(row+1,col-1, rows, cols) == 1):
        """TODO"""
        if grid[row+1][col-1] == 1:
            alive_count += 1
    if(check(row+1,col, rows, cols) == 1):
        """TODO"""
        if grid[row+1][col] == 1:
            alive_count += 1
    if(check(row+1,col+1, rows, cols) == 1):
        """TODO"""
        if grid[row+1][col+1] == 1:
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
    
    # TODO: Iterate through every cell in the `grid`.
    # TODO: Use your `count_neighbors` function to find out how many neighbors it has.
    # TODO: Apply the 4 Rules of Life to determine if it should be 1 (alive) or 0 (dead) in `next_grid`.
    for i in range (rows):
        for j in range (cols):
            ac = count_neighbors(grid, i, j)
            #fewer than 2 live neigbours
            if ac < 2 and grid[i][j] == 1:
                next_grid[i][j] = 0
            elif ac >= 2 and ac <= 3 and grid[i][j] == 1:
                next_grid[i][j] = 1
            elif ac > 3 and grid[i][j] == 1:
                next_grid[i][j] = 0
            elif ac == 3 and grid[i][j] == 0:
                next_grid[i][j] = 1

    return next_grid

def check(row, col, row_max, col_max):
    """TODO"""
    status = 1
    #cell lies inside grid
    if (not(row >= 0 and row <= row_max-1) == True) or (not(col >= 0 and col <= col_max-1) == True):
        status *= 0
    return status
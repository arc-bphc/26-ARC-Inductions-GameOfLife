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

    Note - this code is written with the assumption that 1 symbolises an alive person in the cell and 0 symbolises a dead person
    """
    
    alive_count = 0
    for r in [-1,0,1]:
        for c in [-1,0,1]:
            if r==0 and c==0:
                continue
            elif len(grid)> row+r >=0 and len(grid[0])> col+c >=0:
                if grid[row+r][col+c]>0:
                    alive_count+=1;
    
                    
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
          must create a new grid to store the updated states, otherwise 
          your changes will mess up the neighbor counts for subsequent cells!
    """
    
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    
    # Create a new blank grid of the same size, filled with 0s (dead cells)
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    # TODO: Iterate through every cell in the `grid`.
    for c_row,grid_row in enumerate(grid):
        for c_col,cell in enumerate(grid_row):
            #    c_row and c_col meand current row and current column
            # TODO: Use your `count_neighbors` function to find out how many neighbors it has.
            # TODO: Apply the 4 Rules of Life to determine if it should be 1 (alive) or 0 (dead) in `next_grid`.
            if grid[c_row][c_col] >0:
                if count_neighbors(grid,c_row,c_col) <2 or count_neighbors(grid,c_row,c_col) >= 4:
                    next_grid[c_row][c_col] = 0
                if 4>count_neighbors(grid,c_row,c_col) >= 2:
                    next_grid[c_row][c_col] = 1
            else:
                if count_neighbors(grid,c_row,c_col) == 3:
                    next_grid[c_row][c_col] = 1
    return next_grid

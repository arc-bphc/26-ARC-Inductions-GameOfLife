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
    cols = len(grid[0])
    
    for dr in [-1, 0, 1]:     #so I've introduced 2 variables dr and dc, which loop between the values -1,0,1
        for dc in [-1, 0, 1]: # these are for checking the neighbours of each cell, like 1,1 is 1 row to the right and then 1 column above.
            if dr==0 and dc==0:      # skip the cell itself because 0,1 means right on top, etc, but 0,0 means the same cell
                continue
            nr = row + dr  #the new row is now the old one plus whichever value dr has currently in the for loop(as the values keep changing in every loop)
            nc = col + dc  # same for columns
            if 0 <= nr < rows and 0 <= nc < cols:   # checks the bounds of the cell in order to not get negative values of length which causes an error.
                alive_count += grid[nr][nc]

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
    
    # Create a new blank grid of the same size, filled with 0 (dead cells)
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors(grid, r, c) #calling the prev function to count
        
            if grid[r][c] == 1 and (neighbors == 2 or neighbors == 3): #these are the conditions to determine whether its alive, dead, or reproduicing.
                next_grid[r][c] = 1
            elif grid[r][c] == 0 and neighbors == 3: #simple if else conditions 
                next_grid[r][c] = 1
    return next_grid

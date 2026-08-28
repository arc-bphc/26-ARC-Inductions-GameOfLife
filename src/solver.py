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

    if (row!=0 and row!=(len(grid)-1) and col!=0 and col!=(len(grid[0])-1)): #For a cell in the interior.
        if grid[row-1][col-1] == 1:
            alive_count += 1
        if grid[row-1][col] == 1:
            alive_count += 1
        if grid[row-1][col+1] == 1:
            alive_count += 1
        if grid[row][col-1] == 1:
            alive_count += 1
        if grid[row][col+1] == 1:
           alive_count += 1
        if grid[row+1][col-1] == 1:
            alive_count += 1
        if grid[row+1][col] == 1:
            alive_count += 1
        if grid[row+1][col+1] == 1:
            alive_count += 1  

    elif (row==0 and col==0): #Top-Left corner
        if grid[row][col+1] == 1:
            alive_count += 1
        if grid[row+1][col] == 1:
            alive_count += 1
        if grid[row+1][col+1] == 1:
            alive_count += 1
    elif (row==0 and col==(len(grid[0])-1)): #Top-Right corner
        if grid[row][col-1] == 1:
            alive_count += 1
        if grid[row+1][col-1] == 1:
            alive_count += 1
        if grid[row+1][col] == 1:
            alive_count += 1 
    elif (row==(len(grid)-1) and col==0): #Bottom-Left corner
        if grid[row-1][col] == 1:
            alive_count += 1
        if grid[row-1][col+1] == 1:
            alive_count += 1
        if grid[row][col+1] == 1:
            alive_count += 1
    elif (row==len(grid)-1 and col==(len(grid[0])-1)): #Bottom-Right corner
        if grid[row-1][col-1] == 1:
            alive_count += 1
        if grid[row-1][col] == 1:
            alive_count += 1
        if grid[row][col-1] == 1:
            alive_count += 1  

    elif (row==0): #Top edge
        if grid[row][col-1] == 1:
            alive_count += 1
        if grid[row][col+1] == 1:
           alive_count += 1
        if grid[row+1][col-1] == 1:
            alive_count += 1
        if grid[row+1][col] == 1:
            alive_count += 1
        if grid[row+1][col+1] == 1:
            alive_count += 1        
    elif (row==(len(grid)-1)): #Bottom Edge
        if grid[row-1][col-1] == 1:
            alive_count += 1
        if grid[row-1][col] == 1:
            alive_count += 1
        if grid[row-1][col+1] == 1:
            alive_count += 1
        if grid[row][col-1] == 1:
            alive_count += 1
        if grid[row][col+1] == 1:
           alive_count += 1
    elif (col==0): #Left Edge
        if grid[row-1][col] == 1:
            alive_count += 1
        if grid[row-1][col+1] == 1:
            alive_count += 1
        if grid[row][col+1] == 1:
            alive_count += 1
        if grid[row+1][col] == 1:
            alive_count += 1
        if grid[row+1][col+1] == 1:
           alive_count += 1
    elif(col==(len(grid[0])-1)): #Right edge
        if grid[row-1][col-1] == 1:
            alive_count += 1
        if grid[row-1][col] == 1:
            alive_count += 1
        if grid[row][col-1] == 1:
            alive_count += 1
        if grid[row+1][col-1] == 1:
            alive_count += 1
        if grid[row+1][col] == 1:
           alive_count += 1

    return (alive_count)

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
    for i in range(rows):
            for x in range(cols):
                
    # TODO: Use your `count_neighbors` function to find out how many neighbors it has.
                count = count_neighbors(grid,i,x) 

    # TODO: Apply the 4 Rules of Life to determine if it should be 1 (alive) or 0 (dead) in `next_grid`.
                if grid[i][x] == 1: #If the cell is currently alive
                    if (count<2):
                        next_grid[i][x] = 0
                    elif (count<4):
                        next_grid[i][x] = 1
                    else:
                        next_grid[i][x] = 0
                else:  #If the cell is dead.
                    if (count==3):
                        next_grid[i][x] = 1    #Come alive my child

    return next_grid
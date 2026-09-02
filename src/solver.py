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
    nr= len(grid)
    nc= len(grid[0])
    count=0
    '''
    +++           +++  
    +.+ or +.+ or +.+
    +++    +++ 
    
    '''

    for i in range(-1, 2):
        for j in range(-1, 2):                     # to index into all the neighbor cells
            if i == 0 and j == 0:
                continue                            # to skip the center cell since the neighbor count is required for each
            r = row + i                         
            c = col + j
            if 0 <= r < nr and 0 <= c < nc:         # this effectively deals with the boundary conditions
                if grid[r][c] == 1:                 #for example: if the cell is in the first row r=0, when i attains -1 controlis unable to enter this if block hence no counting occurs 
                    count += 1

    return count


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
    for i in range(0,len(grid)):
        for j in range(0,len(grid[0])):
            neighbors = count_neighbors(grid, i, j)
            '''                                           # you may ignore this, this part is for my reference(caveat) 
            if neighbors < 2:                             # strictly lesser than 2 (underpopulation)
                 next_grid[i][j]=0
            #elif neighbors == 2 or neighbors == 3:       # my mistake here i was causing dead cells to reincarnate only because they had two neighbors
                 #next_grid[i][j]=1
            elif neighbors > 3:                           
                 next_grid[i][j]=0
            elif neighbors ==3 and grid[i][j]==0:         #condition for reproduction
                 next_grid[i][j]=1
            '''

            if grid[i][j] == 1:  # Cell is alive
                if neighbors == 2 or neighbors == 3:
                    next_grid[i][j] = 1
                else:
                    next_grid[i][j] = 0                  #deals with for overpopulation when neighbors>3 and cell is killed if it has less than 2 living neighbors

            else:  # Cell is dead
                if neighbors == 3:
                    next_grid[i][j] = 1                  #to allow reproduction
                else:
                    next_grid[i][j] = 0                  #this ensures that having two living neighbors will not lead to the cell's reincarnation
    return next_grid 
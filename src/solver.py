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
    # TODO: Could try implementing for non rectangular arbitrary grid spaces.
    # TODO: Implement some kind of metadata to be able to efficiently check and traverse for arbitrary grid spaces.
    r = -1
    c = -1
    while r<=1:
        if(r+row<0):
            r+=1;
            continue;
        if(r+row>=len(grid)):
            break#Btw continue would also just have been fine, but then we would have had to first incremented then put the continue statement.
        while c<=1:
            if(c+col<0):
                c+=1
                continue
            if(c+col>=len(grid[row+r])):#Over here check for length of individual row in order to be able to deal with non rectangular grids.
                break
            if(c==0 and r == 0):#Should not count oneself as alive neighbour.
                c+=1
                continue
            if(grid[row+r][col+c]==1):
                alive_count+=1
                c+=1
            else:
                c+=1
        r+=1
        c=-1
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
    #TODO: Would also have to change this piece of code if I were to implement the non standard geometry.
    #Feels like the grid the authors of this problem has defined is rectangular, therefore, writing code wrt to that
    r = 0
    c = 0
    while(r<rows):
        c = 0;
        while(c<cols):
            neighbors= count_neighbors(grid,r,c);
            if(neighbors<=1):
                next_grid[r][c]=0;
            elif(neighbors==2):
                if(grid[r][c]==1):
                    next_grid[r][c]=1;
                else:
                    next_grid[r][c]=0;
            elif(neighbors==3):
                next_grid[r][c]=1;
            elif(neighbors>=4):
                next_grid[r][c]=0;
            c+=1
        r+=1
    return next_grid
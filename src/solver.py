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
    dr = [row-1,row,row+1]
    dc = [col-1,col,col+1]
    for i in dr:
        for j in dc:
            if i>=0 and i<rows and j >=0 and j<cols:
                if i == row and j == col:
                    continue
                if grid[i][j]==1:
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

    for i in range(rows):
        for j in range(cols):
            neighbours = count_neighbors(grid,i,j)
            if neighbours<2 and grid[i][j]== 1:
                next_grid[i][j]=0
            elif (neighbours==2 or neighbours==3) and grid[i][j]==1:
                next_grid[i][j]=1
            elif neighbours>3 and grid[i][j]==1:
                next_grid[i][j]=0
            elif neighbours == 3 and grid[i][j]==0:
                next_grid[i][j]=1
    return next_grid
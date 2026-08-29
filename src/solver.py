#---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):

    alive_count = 0

    for r in range(row-1,row+2):
        for c in range (col-1,col+2):

            if r==row and c==col:
                continue
            elif 0<=r<len(grid) and 0<=c<len(grid[0]):
                if grid[r][c]==1:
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
    
    for row in len(grid):
        for col in len(grid[0]):

            alive_neighbours=count_neighbors(grid,row,col)

            if grid[row][col]==1:

                if alive_neighbours==2 or alive_neighbours==3:
                    next_grid[row][col]=1

                else:
                    next_grid[row][col]=0

            if grid[row][col]==0:

                if alive_neighbours==3:
                    next_grid[row][col]=1

                else:
                    next_grid[row][col]=0     

    return next_grid
#---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):
    alive_count = 0
    dirs = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1,-1], [1,0], [1,1]]
    if(len(grid)!=0):
        for irow,icol in dirs:
            r, c = row + irow, col + icol
            if (0<=r<len(grid) and 0<=c<len(grid[0])):
                if(grid[r][c]):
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
    
    # TODO: Iterate through every cell in the `grid`.
    for r in range(0, rows, 1):
        for c in range(0, cols, 1):
            alive_count = count_neighbors(grid, r, c)
            if (grid[r][c]):
                if(alive_count == 2 or alive_count == 3):
                    next_grid[r][c] = 1;
            else:
                if (alive_count == 3):
                    next_grid[r][c] = 1;
        
    # TODO: Use your `count_neighbors` function to find out how many neighbors it has.
    # TODO: Apply the 4 Rules of Life to determine if it should be 1 (alive) or 0 (dead) in `next_grid`.

    return next_grid

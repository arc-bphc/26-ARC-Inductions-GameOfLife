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
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for x, y in directions:
        r = row + x
        c = col + y

        #Checking if the neighbour is at a boundary/corner
        if(0 <= r < len(grid) AND 0 <= c < len(grid[0]))
            #Checking if neighbour is alive
            if(grid[r][c] == 1)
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
    


    for r, c in grid:
        count = count_neighbours(grid, r, c)
        if(grid[r][c] == 1):
            if(count < 2):
                next_grid[r][c] = 0
            elif(count > 3):
                next_grid[r][c] = 0
            else:
                next_grid[r][c] = 1
        else:
            if(count == 3):
                next_grid[r][c] = 1

    return next_grid
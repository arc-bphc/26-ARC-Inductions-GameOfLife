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

        # in grid[][] square brackets take index numbers
    # storing the values in neighbouring cells in lists
        # index number corresponding to neighbour location in neighbour status 
        # top_left = 0 ; top = 1 ; top_right = 2 ; left = 3; right = 4; bottom_left = 5; bottom = 6 ; bottom_right = 7


    neighbor_status = [grid[row-1][col-1], #0
                       grid[row-1][col],   #1
                       grid[row-1][col+1], #2
                       grid[row][col-1],   #3
                       grid [row][col+1],  #4
                       grid[row+1][col-1], #5
                       grid[row+1][col],   #6
                       grid[row+1][col+1]] #7

    # boundary conditions 
    # index number of row/column cant be negative 
    # index number of row / column cant be greater than index number of last row/column (grid length - 1)
    # if these boundary conditions are exceeded we set value of these neighbour locations to 0 in our list 
    # this will exclude them from live calculation 

    if row-1 < 0:
        neighbor_status[0] = 0
        neighbor_status[1] = 0
        neighbor_status[2] = 0
    if col-1 < 0:
        neighbor_status[0] = 0
        neighbor_status[3] = 0
        neighbor_status[5] = 0

    if row + 1 > len(grid) - 1 : 
        neighbor_status[5] = 0
        neighbor_status[6] = 0
        neighbor_status[7] = 0
    if col + 1 > len(grid) -1 : 
        neighbor_status[2] = 0
        neighbor_status[4] = 0
        neighbor_status[7] = 0

    #checking alive status of each neighbour, increment 1 to alive counter if alive 
    for cell in neighbor_status:
        if cell == 1:
            alive_count += 1

    return alive_count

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

    return next_grid
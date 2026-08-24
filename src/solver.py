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

    for v_cc in range(-1,2):           #Change in Coloumn
        for v_cr in range(-1,2):       #Change in Row
            v_nr = row + v_cr       # Neighbour row
            v_nc = col + v_cc       # Neighbour Coloumn

            if v_cr == 0 and v_cc == 0: #Stops from counting the cell itself.
                continue
            if 0 <= v_nr < len(grid) and 0 <= v_nc < len(grid[0]):       #Doesnt count outstide the grid     
                if grid[v_nr][v_nc] == 1:       # Alive = 1 , Dead = 0
                    alive_count += 1

    return alive_count

#---------------------------- TASK 2 - \---------------------------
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
    for rows in range(rows):
        for cols in range(cols):
            neighbours = count_neighbors(grid, rows, cols)

            if grid[rows][cols] == 1:

                if neighbours == 2 or neighbours == 3:
                    next_grid[rows][cols] = 1
                else:
                    next_grid[rows][cols] = 0
            else: 
                if neighbours == 3:
                    next_grid[rows][cols] = 1
                else:
                    next_grid[rows][cols] = 0
    return next_grid    
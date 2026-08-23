#---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):
    """
    Counts the number of alive neighbors for a specific cell in the grid.
    A cell can have up to 8 neighbors (horizontal, vertical, and diagonal).\
    
    Args:
        grid (list of lists): The current 2D state of the game.
        row (int): The row index of the cell.
        col (int): The column index of the cell.
        
    Returns:
        int: The total number of alive neighbors (0 to 8).
    """


    directions = [
    (-1, -1),  # top-left
    (-1,  0),  # top
    (-1,  1),  # top-right
    ( 0, -1),  # left
    ( 0,  1),  # right
    ( 1, -1),  # bottom-left
    ( 1,  0),  # bottom
    ( 1,  1),  # bottom-right
    ]
    alive_count = 0

    for x,y in directions:
        row_neighbour = row+x
        col_neighbour = col+y
        if row_neighbour < 0 or row_neighbour >= len(grid) or col_neighbour < 0 or col_neighbour >= len(grid[0]):
            continue
        neighbour_cell = grid[row_neighbour][col_neighbour]
        if neighbour_cell == 1:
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
    
    # TODO: Iterate through every cell in the `grid`.
    for row in range(rows):
        for col in range(cols):
            current = grid[row][col]
            neighbors = count_neighbors(grid, row, col)
            if current == 1:  # Cell is currently alive
                if neighbors < 2 or neighbors > 3:
                    next_grid[row][col] = 0  # Cell dies
                else:
                    next_grid[row][col] = 1  # Cell stays alive

            else:  # Cell is currently dead
                if neighbors == 3:
                    next_grid[row][col] = 1  # Cell becomes alive
                else:
                    next_grid[row][col] = 0  # Cell stays dead

    # TODO: Use your `count_neighbors` function to find out how many neighbors it has.
    # TODO: Apply the 4 Rules of Life to determine if it should be 1 (alive) or 0 (dead) in `next_grid`.

    return next_grid
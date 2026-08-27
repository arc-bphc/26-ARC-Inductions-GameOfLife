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
    total_rows = len(grid)
    total_cols = len(grid[0]) if total_rows > 0 else 0
    alive_count = 0
    
    for drow in [-1, 0, 1]:               # Check neighbouring rows
        for dcol in [-1, 0, 1]:           # Check neighbouring columns
            if drow == 0 and dcol == 0:   # Skip the current cell
                continue
            neighbor_row = row + drow     # Absolute position of the respective rows
            neighbor_col = col + dcol     # Absolute position of the respective columns

            if 0 <= neighbor_row < total_rows and 0 <= neighbor_col < total_cols:   # To make sure the rows stay in the board
                if grid[neighbor_row][neighbor_col] == 1:                           # Check if the neighbour is alive
                    alive_count += 1                                                # If alive, add to count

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
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]       # Making a new grid of the same size, filled with 0s (dead cells)

    for r in range(rows):
        for c in range(cols):
            count = count_neighbors(grid, r, c)                       # Number of alive neighbours
            current = grid[r][c]                                      # Whether the current cell is dead or alive

            if current == 1:                                          # If current cell is alive,
                if count == 2 or count == 3:                          # If there are 2 or 3 neighbours
                    next_grid[r][c] = 1                               # Cell will continue to live in  the next iteration
                else:                                                 # If not 2 or 3 neighbours,
                    next_grid[r][c] = 0                               # It will become dead in the next iteration

            elif current == 0:                                        # If current cell is dead,
                if count == 3:                                        # If there are three alive neighbours,
                    next_grid[r][c] = 1                               # Current cell will become alive in the next iteration
                else:                                                 # If not 3 neighbours,
                    next_grid[r][c] = 0                               # It will stay dead in the next iteration
    
    return next_grid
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
    cols = len(grid[0]) if rows > 0 else 0

    # Check all 8 surrounding offsets: (-1,-1) through (1,1), skipping (0,0).
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue  # skip the cell itself

            r, c = row + dr, col + dc

            # Bounds check — cells past the edge of the grid don't exist
            # and don't count as neighbors (no wraparound).
            if r < 0 or r >= rows or c < 0 or c >= cols:
                continue

            alive_count += grid[r][c]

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
    
    # Iterate through every cell, count its neighbors, and apply the
    # 4 Rules of Life based on the cell's CURRENT state.
    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors(grid, r, c)
            alive = grid[r][c] == 1

            if alive and neighbors in (2, 3):
                next_grid[r][c] = 1        # survival
            elif not alive and neighbors == 3:
                next_grid[r][c] = 1        # reproduction
            else:
                next_grid[r][c] = 0        # dies or stays dead

    return next_grid

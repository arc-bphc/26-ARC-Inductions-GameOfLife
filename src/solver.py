#---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):
    """
    Counts the number of alive neighbors for a specific cell in the grid.
    A cell can have up to 8 neighbors (horizontal, vertical, and diagonal).
    """
    alive_count = 0
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    
    for r_offset in [-1, 0, 1]:
        for c_offset in [-1, 0, 1]:
            if r_offset == 0 and c_offset == 0:
                continue
            
            n_row = row + r_offset
            n_col = col + c_offset
            
            if 0 <= n_row < rows and 0 <= n_col < cols:
                alive_count += grid[n_row][n_col]

    return alive_count

#---------------------------- TASK 2 ----------------------------
def compute_next_generation(grid):
    """
    Generates the next state of the grid based on Conway's rules.
    """
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    
    # Create a new blank grid of the same size, filled with 0s (dead cells)
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors(grid, r, c)
            is_alive = grid[r][c] == 1
            
            if is_alive:
                if neighbors < 2:
                    next_grid[r][c] = 0 # Underpopulation
                elif neighbors in [2, 3]:
                    next_grid[r][c] = 1 # Survival
                else:
                    next_grid[r][c] = 0 # Overpopulation
            else:
                if neighbors == 3:
                    next_grid[r][c] = 1 # Reproduction
                else:
                    next_grid[r][c] = 0

    return next_grid
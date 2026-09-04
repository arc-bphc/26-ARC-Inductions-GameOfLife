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
    alive_count = 0

    # Check all 8 neighboring directions (offset relative to the target cell)
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            # Skip the target cell itself
            if dr == 0 and dc == 0:
                continue

            r = row + dr
            c = col + dc

            # Ensure the neighbor is within grid boundaries
            if 0 <= r < rows and 0 <= c < cols:
                alive_count += grid[r][c]

    return alive_count


def compute_next_generation(grid):
    """
    Calculates and returns the grid state for the next generation based on Game of Life rules.
    """
    rows = len(grid)
    cols = len(grid[0])

    # Create a new grid for the next generation to avoid mutating during evaluation
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors(grid, r, c)
            is_alive = grid[r][c] == 1

            # Rule 1 & 3: Underpopulation (< 2) or Overpopulation (> 3) -> Dies
            # Rule 2: Live cell with 2 or 3 neighbors -> Lives
            # Rule 4: Dead cell with 3 neighbors -> Born
            if is_alive and (neighbors == 2 or neighbors == 3):
                next_grid[r][c] = 1
            elif not is_alive and neighbors == 3:
                next_grid[r][c] = 1
            else:
                next_grid[r][c] = 0

    return next_grid
    # TODO: Implement your neighbor-counting logic here!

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

    # Create a blank grid of the same size
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors(grid, r, c)
            is_alive = grid[r][c] == 1

            if is_alive and (neighbors == 2 or neighbors == 3):
                next_grid[r][c] = 1
            elif not is_alive and neighbors == 3:
                next_grid[r][c] = 1
            else:
                next_grid[r][c] = 0

    return next_grid

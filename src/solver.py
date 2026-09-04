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
    
    # Loop through the row above, the current row, and the row below (-1, 0, 1)
    for i in range(-1, 2):
        # Loop through the column left, current column, and right column (-1, 0, 1)
        for j in range(-1, 2):
            
            # We don't want to count the cell itself as its own neighbor
            if i == 0 and j == 0:
                continue
            
            neighbor_row = row + i
            neighbor_col = col + j
            
            # Check if the neighbor is actually inside the grid boundaries
            if 0 <= neighbor_row < rows and 0 <= neighbor_col < cols:
                # If the cell is 1 (alive), add it to our count
                if grid[neighbor_row][neighbor_col] == 1:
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
    
    # Iterate through every single cell in the grid
    for r in range(rows):
        for c in range(cols):
            
            # Find out how many neighbors this specific cell has
            neighbors = count_neighbors(grid, r, c)
            
            # If the current cell is ALIVE
            if grid[r][c] == 1:
                # Rule 1 & Rule 3: Dies from underpopulation or overpopulation
                if neighbors < 2 or neighbors > 3:
                    next_grid[r][c] = 0
                
                # Rule 2: Survives on to the next generation
                elif neighbors == 2 or neighbors == 3:
                    next_grid[r][c] = 1
            
            # If the current cell is DEAD
            else:
                # Rule 4: Reproduction (comes to life if exactly 3 neighbors)
                if neighbors == 3:
                    next_grid[r][c] = 1
                
                # Otherwise, it just stays dead (which is already 0 in next_grid)

    return next_grid
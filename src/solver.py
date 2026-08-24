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

        #Checking if the neighbor is at a boundary/corner
        if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
            #Checking if neighbo is alive
            if grid[r][c] == 1:
                alive_count += 1


    return alive_count

#---------------------------- TASK 2 ----------------------------
def compute_next_generation(grid):
    
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    
    # Create a new blank grid of the same size, filled with 0s (dead cells)
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    


    for r in range(rows):
        for c in range(len(grid[r])):
            #Counting the living neighbors by calling count_neighbors
            count = count_neighbors(grid, r, c)

            #Applying rules
            if grid[r][c] == 1:
                if count < 2:
                    next_grid[r][c] = 0
                elif count > 3:
                    next_grid[r][c] = 0
                else:
                    next_grid[r][c] = 1
            else:
                if count == 3:
                    next_grid[r][c] = 1

    return next_grid
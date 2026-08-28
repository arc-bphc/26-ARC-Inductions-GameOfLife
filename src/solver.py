```python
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
    
    for r in range(row - 1, row + 2):
        for c in range(col - 1, col + 2):
            
            # Don't count the cell itself
            if r == row and c == col:
                continue
            
            # Check that the neighbor is inside the grid
            if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
                if grid[r][c] == 1:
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
    
    # Create a new blank grid
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    # Check every cell
    for row in range(rows):
        for col in range(cols):
            neighbors = count_neighbors(grid, row, col)
            
            # Conway's Game of Life rules
            
            # Rule 1 & 2:
            # A live cell survives with 2 or 3 neighbors
            if grid[row][col] == 1:
                if neighbors == 2 or neighbors == 3:
                    next_grid[row][col] = 1
            
            # Rule 3:
            # A dead cell becomes alive with exactly 3 neighbors
            else:
                if neighbors == 3:
                    next_grid[row][col] = 1
            
            # Rule 4:
            # All other cells remain/become dead (already 0)

    return next_grid
```

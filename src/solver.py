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
    
    # Checking all 8 possible neighbors (top, left, right, bottom, 4 diagonal neighbors)
    for r in range(row - 1, row + 2):
     for c in range(col - 1, col + 2):

            # Skipping the taken cell itself
            if r == row and c == col:
                continue

            # Checking if the choosen position is inside the grid
            if 0 <= r < len(grid) and 0 <= c < len(grid[0]):

                # Checking if the neighbor is alive 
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
    
    # Create a new blank grid of the same size, filled with 0s (dead cells)
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    # TODO: Iterate through every cell in the `grid`.
    # TODO: Use your `count_neighbors` function to find out how many neighbors it has.
    # TODO: Apply the 4 Rules of Life to determine if it should be 1 (alive) or 0 (dead) in `next_grid`.


    # Checking every cell in the grid
    for row in range(rows):
        for col in range(cols):

            # Finding the number of alive neighbours 
            neighbors = count_neighbors(grid, row, col)

            # Now, applying the 4 rules of Conway were: 
            # Underpopulation: Any live cell with fewer than two live neighbors dies.
            # Survival: Any live cell with two or three live neighbors lives on to the next generation.
            # Overpopulation: Any live cell with more than three live neighbors dies.
            # Reproduction: Any dead cell with exactly three live neighbors becomes a live cell.

            # If the cell is alive
            if grid[row][col] == 1:

                # Survival rule:
                # Cell stays alive if it has 2 or 3 neighbours
                if neighbors == 2 or neighbors == 3:
                    next_grid[row][col] = 1

                # Underpopulation or overpopulation:
                # Cell dies if neighbours are less than 2 or more than 3
                else:
                    next_grid[row][col] = 0


            # If the cell is dead
            else:

                # Reproduction rule:
                # Dead cell becomes alive if it has exactly 3 neighbours
                if neighbors == 3:
                    next_grid[row][col] = 1

                else:
                    next_grid[row][col] = 0


    return next_grid

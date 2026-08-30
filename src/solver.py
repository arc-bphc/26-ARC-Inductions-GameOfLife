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
    
    offsets = [-1, 0, 1]

    for r in offsets:
        for c in offsets:
            try:
                # pp explained how negative values exists and is like unsigned int in cpp 🙂wtf
                if row + r < 0 or col + c < 0:
                    continue
                alive_count += grid[row + r][col + c]
            except IndexError:
                continue

    # since we added thevalueof point we are observing/selected, we have to remove it to count the real number of alive neighbhors , i could unneccasarily overcomplicate it with an if else loll
    alive_count -= grid[row][col]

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
    #bruhh i didnt visualize the code  and i would have definitely modified the old grid loll
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
 
    for R in range(len(grid)):
        for C in range(len(grid[R])):
 
            n = count_neighbors(grid, R, C)  
 
            if grid[R][C] == 1 and (n == 2 or n == 3):
                next_grid[R][C] = 1
            elif grid[R][C] == 1 and (n < 2 or n > 3):
                next_grid[R][C] = 0
            elif grid[R][C] == 0 and n == 3:
                next_grid[R][C] = 1
            else:
                next_grid[R][C] = 0
 
    return next_grid

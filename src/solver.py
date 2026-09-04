def count_neighbors(grid, row, col):
    alive_count = 0
    rows = len(grid)
    cols = len(grid[0])
    for i in range(row-1,row+2): 
        for j in range(col-1,col+2):
            if (i == row and j == col):
                continue
            if (i >= 0 and i < rows and j >= 0 and j < cols): #testing if element is beyond or within bounds of grid
                alive_count += grid[i][j] #only increases count if neighbor is alive
    return alive_count

def compute_next_generation(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    
    # Create a new blank grid of the same size, filled with 0s (dead cells)
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            num = count_neighbors(grid, r, c)
            if grid[r][c] == 1: #rules for live cell
                if num < 2 or num > 3:
                    next_grid[r][c] = 0
                else:
                    next_grid[r][c] = 1
            else: #rules for dead cell
                if num == 3:
                    next_grid[r][c] = 1
    return next_grid

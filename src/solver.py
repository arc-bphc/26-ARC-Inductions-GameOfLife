#---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    alive_count = 0

    D = [(-1, -1), (-1, 0), (-1, 1),( 0, -1),( 0, 1),( 1, -1), ( 1, 0), ( 1, 1) ]

    for i,j in D:
        r = row + i
        c = col + j
        if 0 <= r < rows and 0 <= c < cols:
            if grid[r][c] == 1:
                alive_count += 1
    return alive_count



#---------------------------- TASK 2 ----------------------------
def compute_next_generation(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for r in range(rows):
        for c in range(cols):
            
            neighbors = count_neighbors(grid, r, c)
            
            if grid[r][c] == 1:
                if neighbors in (2, 3):
                    next_grid[r][c] = 1
                else:
                    next_grid[r][c] = 0
            else:
                if neighbors == 3:
                    next_grid[r][c] = 1
                else:
                    next_grid[r][c] = 0

    return next_grid

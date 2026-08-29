#---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):
    alive_count = 0
    dirs = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1,-1], [1,0], [1,1]]
    if(len(grid)!=0):
        for irow,icol in dirs:
            r, c = row + irow, col + icol
            if (0<=r<len(grid) and 0<=c<len(grid[0])):
                if(grid[r][c]):
                    alive_count+=1   
    return alive_count

#---------------------------- TASK 2 ----------------------------

def compute_next_generation(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for r in range(0, rows, 1):
        for c in range(0, cols, 1):
            alive_count = count_neighbors(grid, r, c)
            if (grid[r][c]):
                if(alive_count == 2 or alive_count == 3):
                    next_grid[r][c] = 1;
            else:
                if (alive_count == 3):
                    next_grid[r][c] = 1;

    return next_grid

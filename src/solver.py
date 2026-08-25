def count_neighbors(grid, row, col):
    alive_count = 0
    rows = len(grid)
    cols = len(grid[0])
    for i in [-1,0,1]:
        for j in [-1,0,1]:
            if i ==0 and j==0:
                continue
            else:
                neighbour_row = row + i
                neighbour_column = col + j
                if 0<=neighbour_row<rows and 0<=neighbour_column<cols:
                    if grid[neighbour_row][neighbour_column] == 1:
                        alive_count += 1
                    else:
                        alive_count = alive_count
    return alive_count

def compute_next_generation(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    for row in range(rows):
        for col in range(cols):
            alive_count = count_neighbors(grid,row,col)
            if grid[row][col] == 1:
                if alive_count <2 or alive_count >3:
                    next_grid[row][col] = 0
                else: 
                    next_grid[row][col] = 1               
            else:
                if alive_count == 3:
                    next_grid[row][col] = 1
    return next_grid

#---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):

    rows = len(grid)-1
    cols = len(grid[0])-1
    count = 0
    if row == 0:
        if col ==0:
            if grid[0][1]==1:
                count += 1
            if grid[1][1]==1:
                count += 1
            if grid[1][0]==1:
                count += 1
        elif col == cols:
            if grid[0][cols-1]==1:
                count += 1
            if grid[1][cols-1]==1:
                count += 1
            if grid[1][cols]==1:
                count += 1
        else:
            if grid[0][col+1]==1:
                count += 1
            if grid[0][col-1]==1:
                count += 1
            if grid[1][col+1]==1:
                count += 1
            if grid[1][col-1]==1:
                count += 1
            if grid[1][col]==1:
                count += 1
    elif col ==0:
        if row ==0:
            if grid[0][1]==1:
                count += 1
            if grid[1][1]==1:
                count += 1
            if grid[1][0]==1:
                count += 1
        elif row == rows:
            if grid[row-1][0]==1:
                count+=1
            if grid[row-1][1]==1:
                count+=1
            if grid[row][1]==1:
                count+=1
            
        else:
            if grid[row+1][0]==1:
                count += 1
            if grid[row-1][0]==1:
                count += 1
            if grid[row+1][1]==1:
                count += 1
            if grid[row-1][1]==1:
                count += 1
            if grid[row][1]==1:
                count += 1
    elif row ==rows:
        if col ==cols:
            if grid[row-1][col]==1:
                count+=1
            if grid[row-1][col-1]==1:
                count+=1
            if grid[row][col-1]==1:
                count+=1
        elif col ==0:
            if grid[row-1][0]==1:
                count+=1
            if grid[row-1][1]==1:
                count+=1
            if grid[row][1]==1:
                count+=1
        else:
            if grid[row-1][col]==1:
                count+=1
            if grid[row-1][col+1]==1:
                count+=1
            if grid[row-1][col-1]==1:
                count+=1
            if grid[row][col+1]==1:
                count+=1
            if grid[row-1][col-1]==1:
                count+=1
    elif col==cols:
        if row==rows:
            if grid[row-1][col]==1:
                count+=1
            if grid[row-1][col-1]==1:
                count+=1
            if grid[row][col-1]==1:
                count+=1
        elif row==0:
            if grid[0][cols-1]==1:
                count += 1
            if grid[1][cols-1]==1:
                count += 1
            if grid[1][cols]==1:
                count += 1
        else:
            if grid[row][col-1]==1:
                count+=1
            if grid[row+1][col-1]==1:
                count+=1
            if grid[row-1][col-1]==1:
                count+=1
            if grid[row-1][col]==1:
                count+=1
            if grid[row+1][col]==1:
                count+=1
    elif row>rows:
        pass
    elif col>cols:
        pass
    else:
        if grid[row][col+1]==1:
            count+=1
        if grid[row][col-1]==1:
            count+=1
        if grid[row+1][col+1]==1:
            count+=1
        if grid[row+1][col-1]==1:
            count+=1
        if grid[row-1][col+1]==1:
            count+=1
        if grid[row-1][col-1]==1:
            count+=1
        if grid[row+1][col]==1:
            count+=1
        if grid[row-1][col]==1:
            count+=1
    return count

def compute_next_generation(grid)
    rows = len(grid)
    cols = len(grid[0]) 
 
    new_grid = [[0 for _ in range(cols)] for _ in range(rows)]
 
    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors(grid, r, c)
            alive = grid[r][c] == 1
 
            if alive and neighbors in (2, 3):
                new_grid[r][c] = 1
            elif not alive and neighbors == 3:
                new_grid[r][c] = 1
            else:
                new_grid[r][c] = 0
 
    return new_grid

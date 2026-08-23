#---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):
    count = 0
    for r in range(row - 1, row + 2):
        for c in range(col - 1, col + 2):
            # Skip the cell itself
            if r == row and c == col:
                continue
            # Check that the position exists
            if r >= 0 and r < len(grid) and c >= 0 and c < len(grid[0]):
                count += grid[r][c]
    return count

#---------------------------- TASK 2 ----------------------------
def compute_next_generation(grid):
    rows = len(grid)
    cols = len(grid[0])
    new_grid = []
    for r in range(rows):
        new_row = []
        for c in range(cols):
            neighbors = count_neighbors(grid, r, c)
            if grid[r][c] == 1:
                if neighbors == 2 or neighbors == 3:
                    new_row.append(1)
                else:
                    new_row.append(0)
            else:
                if neighbors == 3:
                    new_row.append(1)
                else:
                    new_row.append(0)
        new_grid.append(new_row)
    return new_grid



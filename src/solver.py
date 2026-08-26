#---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):
    """
    Count the number of live neighbors around (row, col).
    Uses bounded edges (cells outside the grid count as dead).
    """
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
 
    count = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            r, c = row + dr, col + dc
            if 0 <= r < rows and 0 <= c < cols:
                count += grid[r][c]
    return count
 
 
def compute_next_generation(grid):
    """
    Apply Conway's Game of Life rules to produce the next generation.
 
    Rules:
      - A live cell with 2 or 3 live neighbors survives.
      - A dead cell with exactly 3 live neighbors becomes alive.
      - All other cells die or stay dead.
    """
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
 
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
 

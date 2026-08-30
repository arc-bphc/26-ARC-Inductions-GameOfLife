def count_neighbors(grid, row, col):
    alive_count = 0
    rows = len(grid)
    cols = len(grid[0])

    for d_row in [-1, 0, 1]:
        for d_col in [-1, 0, 1]:
            if d_row == 0 and d_col == 0:
                continue  # skip the cell itself, it's not its own neighbor

            n_row = row + d_row
            n_col = col + d_col

            # Watch out for edges: skip if the neighbor is outside the grid
            if n_row < 0 or n_row >= rows or n_col < 0 or n_col >= cols:
                continue

            if grid[n_row][n_col] == 1:
                alive_count += 1

    return alive_count


def compute_next_generation(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for row in range(rows):
        for col in range(cols):
            neighbors = count_neighbors(grid, row, col)

            if grid[row][col] == 1:
                if neighbors == 2 or neighbors == 3:
                    next_grid[row][col] = 1
            else:
                if neighbors == 3:
                    next_grid[row][col] = 1

    return next_grid
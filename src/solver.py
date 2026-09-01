def count_neighbors(grid, row, col):
    alive_count = 0

    rows = len(grid)
    cols = len(grid[0])

    for i in range(-1, 2):
        for j in range(-1, 2):

            if i == 0 and j == 0:
                continue

            new_row = row + i
            new_col = col + j

            if 0 <= new_row < rows and 0 <= new_col < cols:
                alive_count += grid[new_row][new_col]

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
                    next_grid[row][col] = 0

            else:

                if neighbors == 3:
                    next_grid[row][col] = 1
                else:
                    next_grid[row][col] = 0

    return next_grid
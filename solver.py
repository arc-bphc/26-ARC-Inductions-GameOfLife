# ---------------------------- TASK 1 ----------------------------

def count_neighbors(grid, row, col):
    """
    Counts the number of alive neighbors for a specific cell in the grid.
    A cell can have up to 8 neighbors.
    """

    rows = len(grid)
    cols = len(grid[0])

    alive_count = 0

    for i in range(-1, 2):
        for j in range(-1, 2):

            # Don't count the cell itself
            if i == 0 and j == 0:
                continue

            # Check that the neighbor is inside the grid
            if (row + i >= 0 and row + i < rows and
                    col + j >= 0 and col + j < cols):

                # Check if the neighbor is alive
                if grid[row + i][col + j] == 1:
                    alive_count += 1

    return alive_count


# ---------------------------- TASK 2 ----------------------------

def compute_next_generation(grid):
    """
    Generates the next state of the grid based on Conway's rules.
    """

    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    # Create a completely new grid
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    # Check every cell
    for r in range(rows):
        for c in range(cols):

            # Count neighbors once
            neighbors = count_neighbors(grid, r, c)

            # If the cell is alive
            if grid[r][c] == 1:

                # Dies from underpopulation or overpopulation
                if neighbors < 2 or neighbors > 3:
                    next_grid[r][c] = 0

                # Survives
                else:
                    next_grid[r][c] = 1

            # If the cell is dead
            else:

                # Becomes alive if exactly 3 neighbors
                if neighbors == 3:
                    next_grid[r][c] = 1

                # Otherwise remains dead
                else:
                    next_grid[r][c] = 0

    return next_grid

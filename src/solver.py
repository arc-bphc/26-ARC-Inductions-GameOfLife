Grid representation used everywhere in this project:
    grid = [
        [0, 1, 0],   <- row 0
        [0, 1, 0],   <- row 1
        [0, 1, 0],   <- row 2
    ]
    grid[row][col]  ->  1 means ALIVE, 0 means DEAD

So grid is a list of rows, and each row is a list of ints.
    len(grid)     = number of rows    (height)
    len(grid[0])  = number of columns (width)
"""


def count_neighbors(grid, row, col):
    """
    TASK 1
    Return how many of the 8 cells surrounding (row, col) are alive.

    The 8 neighbors of X:
        NW  N  NE
         W  X  W
        SW  S  SE

    IMPORTANT: cells on the edge of the grid have fewer than 8 neighbors.
    Anything outside the grid counts as DEAD (this is a "dead border" grid,
    not a wrap-around/toroidal grid).
    """
    rows = len(grid)
    cols = len(grid[0])
    count = 0

    # dr = row offset, dc = column offset. Together they cover all 9 cells
    # in the 3x3 block centered on (row, col).
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):

            # (0, 0) is the cell itself, not a neighbor -> skip it.
            if dr == 0 and dc == 0:
                continue

            r = row + dr
            c = col + dc

            # Bounds check: ignore anything that fell off the edge.
            # NOTE: do NOT use `if r >= 0` alone — negative indexes are legal
            # in Python and would silently wrap to the other side of the grid.
            if 0 <= r < rows and 0 <= c < cols:
                if grid[r][c] == 1:
                    count += 1

    return count


def compute_next_generation(grid):
    """
    TASK 2
    Build and return a BRAND NEW grid for the next generation.

    The four rules:
        1. Underpopulation : alive + fewer than 2 neighbors -> dies
        2. Survival        : alive + 2 or 3 neighbors       -> stays alive
        3. Overpopulation  : alive + more than 3 neighbors  -> dies
        4. Reproduction    : dead  + exactly 3 neighbors    -> becomes alive

    CRITICAL: every cell must be judged against the OLD grid, all at the same
    instant. If you mutate `grid` while looping over it, cells updated early
    will corrupt the neighbor counts of cells updated later. That is why we
    write into a separate `new_grid`.
    """
    rows = len(grid)
    cols = len(grid[0])

    # Start with a fresh all-dead grid of the same size.
    new_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for row in range(rows):
        for col in range(cols):
            neighbors = count_neighbors(grid, row, col)
            alive = grid[row][col] == 1

            if alive:
                # Rules 1, 2, 3 collapse into: survive on 2 or 3.
                new_grid[row][col] = 1 if neighbors in (2, 3) else 0
            else:
                # Rule 4.
                new_grid[row][col] = 1 if neighbors == 3 else 0

    return new_grid

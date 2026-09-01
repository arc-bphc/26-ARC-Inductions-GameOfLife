# ---------------------------- TASK 1 ----------------------------

def count_neighbors(grid, row, col):
    """
    This function counts how many alive cells (1s) are
    present around the given cell.

    Each cell can have a maximum of 8 neighbors:
    top-left, top, top-right,
    left, right,
    bottom-left, bottom, bottom-right.
    """
    alive_count = 0

    # We check up and down row
    for r in range(row - 1, row + 2):

        # We check left & right column
        for c in range(col - 1, col + 2):

            # ERROR IN THE OLD LOGIC:
            # The loops also include the cell itself. Dont count that as cell and its own neighbour 
            
            # CHANGE: (figured this out myself)
           
            if r == row and c == col:
                continue

            # ERROR IN THE OLD LOGIC:
            # We have to be careful when the cell is at an edge or corner of the grid.
            
            # CHANGE: (understood but didnt know how to code it)
            # Check that r and c are actually inside the grid
            
            if 0 <= r < len(grid) and 0 <= c < len(grid[0]):

                # Add the value of the neighboring cell.
                # 1 = alive, 0 = dead.
                alive_count = alive_count + grid[r][c]

    # Return the total number of alive neighbors
    return alive_count


# ---------------------------- TASK 2 ----------------------------

def compute_next_generation(grid):
    """
    Creates the next generation of the Game of Life.

    IMPORTANT:
    We create a completely NEW grid instead of changing
    the original grid while checking it.
    """

    rows = len(grid)

    # returns an empty grid
    if rows == 0:
        return []

    cols = len(grid[0])

    # CHANGE: (used AI to identify this error)
    # Create a new grid filled with 0s.
    
    # This is important because we must not change the original grid while calculating the next generation.
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    # Go through every cell in the grid
    for r in range(rows):
        for c in range(cols):

            # Find the number of alive neighbors
            neighbors = count_neighbors(grid, r, c)

            # --------------------------------------------------
            # RULES FOR A LIVE CELL
            # --------------------------------------------------

            if grid[r][c] == 1:

                # ERROR IN THE OLD LOGIC:
                #(The old code mainly used the number of neighbors without first checking whether the current cell was alive or dead.)
                
                # CHANGE:
                # First check if the current cell is alive.
                
                
                if neighbors == 2 or neighbors == 3:
                    next_grid[r][c] = 1

            

            # --------------------------------------------------
            # RULE FOR A DEAD CELL
            # --------------------------------------------------

            else:

             # Makes the dead cell alive if it has 3 neighbours.
                
                if neighbors == 3:
                    next_grid[r][c] = 1

    return next_grid

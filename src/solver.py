def count_live_neighbours(grid, row, col):
    rows = len(grid)
    cols = len(grid[0])
    live_count = 0
    
    # Directions: Top-Left, Top, Top-Right, Left, Right, Bot-Left, Bot, Bot-Right
    directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
    
    for dr, dc in directions:
        r, c = row + dr, col + dc
        # Look out for the edge of the Mapped Area
        if 0 <= r < rows and 0 <= c < cols:
            if grid[r][c] == 1:  # Assuming 1 is Live and 0 is Dead
                live_count += 1
                
    return live_count

def generate_next_ration(grid):
    if not grid:
        return []
        
    rows = len(grid)
    cols = len(grid[0])
    
    # Generate a brand new Map representing the state at the next Ration
    new_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for r in range(rows):
        for c in range(cols):
            live_neighbors = count_live_neighbours(grid, r, c)
            
            # Apply the Administratum Classification Codes of M25
            if grid[r][c] == 1:  # Live Settlement
                if live_neighbors == 2 or live_neighbors == 3:
                    new_grid[r][c] = 1 # Lives on to the next ration
                else:
                    new_grid[r][c] = 0 # Dies (fewer than 2, or more than 3)
            else:                # Dead Settlement
                if live_neighbors == 3:
                    new_grid[r][c] = 1 # Becomes a live cell
                    
    return new_grid


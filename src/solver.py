def count_neighbors(grid, row, col):
    rows = len(grid)
    cols = len(grid[0])
    live_count = 0
    
    # Directions: Top-Left, Top, Top-Right, Left, Right, Bot-Left, Bot, Bot-Right
    directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
    
    for dr, dc in directions:
        r, c = row + dr, col + dc
        # Look out for the edge of the Mapped Area
        if 0 <= r < rows and 0 <= c < cols:
            if grid[r][c] == 1: 
                live_count += 1
                
    return live_count

def compute_next_generation(grid):
    if not grid:
        return []
        
    rows = len(grid)
    cols = len(grid[0])
    
    new_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for r in range(rows):
        for c in range(cols):
            live_neighbors = count_neighbors(grid, r, c)
            
            # Apply the rules of life
            if grid[r][c] == 1:
                if live_neighbors == 2 or live_neighbors == 3:
                    new_grid[r][c] = 1
                else:
                    new_grid[r][c] = 0
            else:
                if live_neighbors == 3:
                    new_grid[r][c] = 1
                    
    return new_grid
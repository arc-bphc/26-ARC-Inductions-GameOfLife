def count_neighbors(grid, row, col):
    rows = len(grid)
    cols = len(grid[0])
    count = 0
    
    for r_offset in [-1, 0, 1]:
        for c_offset in [-1, 0, 1]:
            # Skip the center cell itself
            if r_offset == 0 and c_offset == 0:
                continue
                
            neighbor_r = row + r_offset
            neighbor_c = col + c_offset
            
            # Enforce grid boundaries
            if 0 <= neighbor_r < rows and 0 <= neighbor_c < cols:
                count += grid[neighbor_r][neighbor_c]
                
    return count 
def compute_next_generation(grid):
    rows = len(grid)
    cols = len(grid[0])
    
    # Initialize a completely empty, isolated new grid
    new_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors(grid, r, c)
            
            if grid[r][c] == 1:
                # Survival rules
                if neighbors == 2 or neighbors == 3:
                    new_grid[r][c] = 1
                # Overpopulation and Underpopulation are handled by the default 0
            else:
                # Reproduction rule
                if neighbors == 3:
                    new_grid[r][c] = 1
                    
    return new_grid

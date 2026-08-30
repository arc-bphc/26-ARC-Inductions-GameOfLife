def count_neighbors(grid, row, col):
    rows = len(grid)
    cols = len(grid[0])
    alive_count = 0
    
    # Check all 8 possible surrounding directions
    for r_offset in [-1, 0, 1]:
        for c_offset in [-1, 0, 1]:
            # Skip the center cell itself
            if r_offset == 0 and c_offset == 0:
                continue 
                
            check_r = row + r_offset
            check_c = col + c_offset
            
            # Boundary check to ensure we don't crash at the edges
            if 0 <= check_r < rows and 0 <= check_c < cols:
                # If the cell is alive (evaluates to 1 or True), increment count
                if grid[check_r][check_c]: 
                    alive_count += 1
                    
    return alive_count

def compute_next_generation(grid):
    rows = len(grid)
    cols = len(grid[0])
    
    # Generate a brand-new blank grid to store the next state
    new_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors(grid, r, c)
            is_alive = grid[r][c]
            
            if is_alive:
                # Rule 2: Survival (2 or 3 neighbors)
                if neighbors == 2 or neighbors == 3:
                    new_grid[r][c] = 1
                # Rules 1 & 3: Under/Overpopulation are handled by default (cell stays 0)
            else:
                # Rule 4: Reproduction (exactly 3 neighbors)
                if neighbors == 3:
                    new_grid[r][c] = 1
                    
    return new_grid

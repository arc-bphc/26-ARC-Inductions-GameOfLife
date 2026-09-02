#---------------------------- TASK 1 ----------------------------
import numpy as np
def count_neighbors(grid, row, col):
    """
    Counts the number of alive neighbors for a specific cell in the grid using zero padding slicing
    """
    grid_np = np.array(grid)

    """ add dummy neighbours around the border"""
    padded = np.pad(grid_np, pad_width=1,mode='constant',constant_values=0) #padding to make sure that the edge people also get a 3x3 matrix of neighbours

    """ extract 3x3 matrix centered the cell [r][c] with it's neighbours"""

    sub_n= padded[row:row+3, col:col+3] 
    return int(np.sum(sub_n) - grid[row][col]) # the sum of elements in the sub_n - the p value itself is the live neighbours count






            



    """"
    Args:
        grid (list of lists): The current 2D state of the game.
        row (int): The row index of the cell.
        col (int): The column index of the cell.
        
    Returns:
        int: The total number of alive neighbors (0 to 8).
    """
    
    alive_count = 0
    
    # TODO: Implement your neighbor-counting logic here!

    return alive_count

#---------------------------- TASK 2 ----------------------------
def compute_next_generation(grid):
    """ computes new grid after death and survival"""
    grid_np = np.array(grid)
    row,col = grid_np.shape #assiging the values for row and col from the initial grid 
    next_grid = np.zeros((row,col), dtype=int) #setting the next_grid to zero matrix

    for r in range(row): #fixing a row at a time
         for c in range(col): # checking the columns in each row
            p = grid_np[r][c]
            live_n = count_neighbors(grid,r,c)

             #transtition logic
            if live_n == 3:
                next_grid[r][c] =1
            elif live_n ==2 and p==1:
                next_grid[r][c] =1
            else: 
                next_grid[r][c] =0
    return compute_next_generation.tolist()
#---------------------------- TASK 1 ----------------------------
def count_neighbors(grid, row, col):
 
     # in grid[][] square brackets take index numbers

    # boundary conditions 
    # index number of row/column cant be negative
    # index number of row / column cant be greater than index number of last row/column (grid length - 1)
    # if these boundary conditions are exceeded we set value of these neighbour locations to 0 in our list 
    # this will exclude them from live calculation 
    # included the boundary conditions before passing that index number into grid and storing in our list 

    b_cond_1 = row-1 > -1      # checks top boundary
    b_cond_2 = col-1 > -1      # checks left boundary
    b_cond_3 = row + 1 <= len(grid) - 1    # checks bottom boundary
    b_cond_4 = col + 1 <= len(grid[0]) -1  # check right boundary 
 
    # storing the values in neighbouring cells in lists
    # index number corresponding to neighbour location in neighbour status 

    neighbor_status = [grid[row-1][col-1] if b_cond_1 and b_cond_2 else 0 ,#0 top left
                       grid[row-1][col] if b_cond_1 else 0,                #1 top
                       grid[row-1][col+1] if b_cond_1 and b_cond_4 else 0, #2 top right
                       grid[row][col-1] if b_cond_2 else 0,                #3 left
                       grid [row][col+1] if b_cond_4 else 0,               #4 right
                       grid[row+1][col-1] if b_cond_3 and b_cond_2 else 0, #5 bottom left
                       grid[row+1][col] if b_cond_3 else 0,                #6 bottom
                       grid[row+1][col+1] if b_cond_3 and b_cond_4 else 0] #7 bottom right


    #checking alive status of each neighbour, increment 1 to alive counter if alive 
    for cell in neighbor_status:
        if cell == 1:
            alive_count += 1

    return alive_count


#---------------------------- TASK 2 ----------------------------
def compute_next_generation(grid):
    # Create a new blank grid of the same size, filled with 0s (dead cells)
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    next_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    # apply rules of life to current grid and fill next grid
    r = 0 #var with row index no
    c = 0 #var with column index number 
    while r <= len(grid)-1 and c <= len(grid[0])-1 : #len(grid)-1 and len(grid[0]-1 is cell address of the last cell)
        live_neighbors = count_neighbors(grid,r,c)   #grid is the name of first grid created by engine # returns alive_count 

        #applying rule of life 
        #if it is alive we apply rules 1,2,3
        #if it is dead we check to apply final rule 
        if grid[r][c] == 1 :               # if cell is alive 
            if live_neighbors < 2:         # Underpopulation ; saved to next grid as dead 
                next_grid[r][c] = 0             
            if 2 <= live_neighbors < 4:    # survival ; saved to next grid as live
                next_grid[r][c] = 1
            if live_neighbors > 3:         # overpopulation ; saved to next grid as dead
                next_grid[r][c] = 0

        if grid[r][c] == 0 :
            if live_neighbors == 3:
                next_grid[r][c] = 1        # reproduction ; saved to next grid as live 
            else:
                next_grid[r][c] = 0        # otherwise stays dead 

        # now we have to increment to next cell in the row 
        # make sure to jump to next row if final column of this row reached 

        if c <len(grid[0])-1 :  
            c += 1
        elif c == len(grid[0])-1 :  # if the c used in this loop was the final index number, we set c to 0 and move to next row 
            c = 0
            r +=1
        # but what if we reach final row ? we have defined while loop as such that loop will exit when we reach final cell

    return next_grid



#Bug Fixing_______________________________________________________________________________________________________________________

# INTERATION 1
# bug 1 grid[0] is given back as list, we have subtracted -1 from it, integer arithmetic is not possibel
    #fix = write -1 outside len function
# logic error, for dead cell in compute next gen wrote >3 as condition for reproduction
    #fix change to ==3 

# ITERATION 2
# error : list index is out of range; we cannot pass row+1 as the index to grid[][] as that index number doesnt exist
        # currently even if row/col passed exceeds index number first we have passed it to grid which will return error
        # after that we have applied boundary condition and changed its value to 0
    
    # fix : apply boundary condition before passing the number to grid[][] and storing in list, stores 0 if conditions not met 
# error in comput_next_generation : at end, while incrementing when c= 8, 1st if will make it 9, 
        # second if cathes immediately and moves to next column, this will skip last column entirely
    # fix = use elif instead of if in second part

#ITERATION 3 
# error : edges not rendering in engine , due to logical error in boundary condition, 
        # eg, for cells at top edge, row -1 is negative is considered for boundary condition in each neighbour,
        # so even if one of the neighbour is out of bounds, because we have used and boundary condition becomes false for all 
        # thus neighbor status store all 0 values and alive count = 0 
    #fix2 : fix the boundary conditon, 
            #row -1 >= 0 changed to row-1 > -1, 
            #split boundary condition into 4 different parts and selected relevant combination of condition for each neighbour
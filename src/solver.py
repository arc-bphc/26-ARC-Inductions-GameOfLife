#---------------------------- TASK 1 ----------------------------
def counting_neighbours(grid, row, column):
    count = 0
    for r in range(row - 1, row+2):
        for c in range(column - 1, column+2):
            if (r >= 0 and r < len(grid) and c >= 0 and c < len(grid)):
                if not (r == row and c == column):
                    count = count + grid[r][c]
    return count

# Just for our now test 

grid = [
    [1, 0, 1],
    [0, 1, 0],
    [1, 1, 0]
]


print(counting_neighbours(grid, 0, 1))


#---------------------------- TASK 2 ----------------------------

    def counting_neighbours(grid, row, column):
    count = 0
    for r in range(row - 1, row+2):
        for c in range(column - 1, column+2):
            if (r >= 0 and r < len(grid) and c >= 0 and c < len(grid[0])):
                if not (r == row and c == column):
                    count = count + grid[r][c]
    return count


def compute_next_generation(grid):
    new_grid = []
    for row in range(len(grid)):
        new_grid.append([0] * len(grid[0]))

    for row in range(len(grid)):
        for column in range(len(grid[0])):
            current_cell = grid[row][column]
            count = counting_neighbours(grid, row, column)
            if (current_cell == 1):
                if (count == 2 or count == 3):
                    current_cell = 1
                else:
                    current_cell = 0
            else:
                if (count == 3):
                    current_cell = 1
                else:
                    current_cell = 0
            new_grid[row][column] = current_cell
    return new_grid

# Just for own test 

grid = [
    [1, 0, 1],
    [0, 1, 0],
    [1, 1, 0]
]


result = compute_next_generation(grid)
print(result)

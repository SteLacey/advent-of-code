from helpers.helpers import read_file

def grid_at(grid: list[str], x: int, y: int) -> str:
    return grid[y][x]


def part_2():
    grid = read_file()
    grid_width = len(grid[0])
    grid_height = len(grid)
    squares = 0
    for y in range(grid_height - 1):
        for x in range(grid_width - 1):
            if grid_at(grid, x, y) == '#':
                # can definitely do more optimisation in these loops to check less candidates, but i ran out of time
                for y_2 in range(y, min(y + (grid_height - (grid_width - x)) + 1, grid_height)):
                    for x_2 in range(x+1, x + min(grid_width - x, grid_height - y)):
                        if grid_at(grid, x_2, y_2) == '#':
                            x_diff = x_2 - x
                            y_diff = y_2 - y
                            if y_2 + x_diff > grid_height - 1 or x_2 - y_diff < 0 or x - y_diff < 0 or y + x_diff > grid_height - 1:
                                continue
                            if grid_at(grid, x_2 - y_diff, y_2 + x_diff) == '#' and grid_at(grid, x - y_diff, y + x_diff) == '#':
                                squares += 1
    print(squares)


def part_1():
    grid = read_file()
    grid_width = len(grid[0])
    grid_height = len(grid)
    squares = 0
    for y in range(grid_height-1):
        for x in range(grid_width-1):
            if grid_at(grid, x, y) == '#':
                # look ahead and get distance to next tree
                for x_2 in range(x+1, x + min(grid_width - x, grid_height - y)):
                    if grid_at(grid, x_2, y) == '#':
                        sqr_width = x_2 - x
                        # Check the other corners using the current width
                        if grid_at(grid, x, y+sqr_width) == '#' and grid_at(grid, x_2, y+sqr_width) == '#':
                            squares += 1
    print(squares)


if __name__ == '__main__':
    part_1()
    part_2()
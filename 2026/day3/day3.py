class Grid:
    def __init__(self, grid):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])

    def is_tree(self, r, c):
        return self.grid[r][c] == '#'

    def is_square(self, origin: tuple, size, r_offset=0):
        r, c = origin
        rotations = ((0, r_offset), (size-r_offset, 0), (r_offset, size), (size, size-r_offset))
        for d in rotations:
            new_r, new_c = r + d[0], c + d[1]
            if new_r >= self.rows or new_c >= self.cols or new_r < 0 or new_c < 0:
                return False
            if not self.is_tree(new_r, new_c):
                return False
        return True

    def count_squares(self, origin=(0,0), part2=False):
        cnt = 0
        for r in range(origin[0], self.rows):
            for c in range(origin[1], self.cols):
                for size in range(1, min(self.rows - r, self.cols - c)):
                    if part2:
                        for r_offset in range(size):
                            if self.is_square((r, c), size, r_offset):
                                cnt += 1
                                # print(f'Found square at origin {r, c+r_offset} with size {size} and rotation {r_offset}')
                    else:
                        cnt = cnt + 1 if self.is_square((r, c), size) else cnt
        return cnt 

def day3(filepath, part2=False):
    with open(filepath) as f:
        grid = [[c for c in line.strip()] for line in f.readlines()]
    g = Grid(grid)
    return g.count_squares(part2=part2)


import time
# print(day3("input_sample"))
# print(day3("input_sample2"))
print(day3("input_sample3", part2=True))
print(day3("input_sample", part2=True))
start = time.time()
print(day3("input", part2=True))
end = time.time()
print(end-start)
# yah idk how to optimize lol
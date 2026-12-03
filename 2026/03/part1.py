#!/usr/bin/env python3

import fileinput


class Forest(object):
    def __init__(self):
        self.grid = list()
        self.squares = 0

    def add_row(self, row):
        self.grid.append(list(row.strip()))

    def plot(self, coords: tuple) -> str:
        return self.grid[coords[0]][coords[1]]

    def check_square(self, origin: tuple, offset: tuple) -> bool:
        tl = origin
        tr = (origin[0] + offset[0], origin[1] + offset[1])
        bl = (origin[0] + offset[1], origin[1] - offset[0])
        br = (bl[0] + offset[0], bl[1] + offset[1])

        try:
            if self.plot(tl) == self.plot(tr) == self.plot(bl) == self.plot(br) == "#":
                return True
            else:
                return False
        except IndexError:
            return False


if __name__ == "__main__":
    forest = Forest()
    for line in fileinput.input(encoding="utf-8"):
        forest.add_row(line)

    for x in range(len(forest.grid)):
        for y in range(len(forest.grid[x])):
            if forest.grid[x][y] == "#":
                # found a tree, look ahead on row for other trees
                for next_tree_offset in [
                    i for i, x in enumerate(forest.grid[x][y + 1 :]) if x == "#"
                ]:
                    offset = (0, next_tree_offset + 1)
                    this_tree = (x, y)

                    if forest.check_square(this_tree, offset):
                        # found a square!
                        forest.squares += 1

    print(forest.squares)

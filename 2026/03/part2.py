#!/usr/bin/env python3

import fileinput


class Forest(object):
    def __init__(self):
        self.grid = list()
        self.squares = set()

    def add_row(self, row):
        self.grid.append(list(row.strip()))

    def plot(self, coords: tuple) -> str:
        if coords[0] < 0 or coords[1] < 0:
            raise IndexError
        return self.grid[coords[0]][coords[1]]

    def check_square(self, origin: tuple, offset: tuple) -> bool:
        tl = origin
        tr = (origin[0] + offset[0], origin[1] + offset[1])
        bl = (origin[0] + offset[1], origin[1] - offset[0])
        br = (bl[0] + offset[0], bl[1] + offset[1])

        try:
            if self.plot(tl) == self.plot(tr) == self.plot(bl) == self.plot(br) == "#":
                corners = tuple(sorted([tl, tr, bl, br]))
                self.squares.add(corners)

                return True
            else:
                return False
        except IndexError:
            return False

    def find_trees(self) -> list:
        trees = list()
        for x in range(len(self.grid)):
            for y in [i for i, x in enumerate(self.grid[x]) if x == "#"]:
                trees.append((x, y))
        return trees

    def find_squares(self) -> None:
        trees = forest.find_trees()

        for tl in trees:
            # each t is a tree that we'll consider as the top left corner of a square
            # to search for the top right corner. For each tree in that square, calculate
            # it's offset from t, and use that to test for a square
            for tr in [t for t in trees if t[0] >= tl[0] and t[1] >= tl[1]]:
                if tl == tr:
                    # skip same tree
                    continue
                offset = (tr[0] - tl[0], tr[1] - tl[1])
                forest.check_square(tl, offset)


if __name__ == "__main__":
    forest = Forest()
    for line in fileinput.input(encoding="utf-8"):
        forest.add_row(line)

    forest.find_squares()

    print(len(forest.squares))

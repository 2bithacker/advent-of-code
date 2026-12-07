#!/usr/bin/env python3

import fileinput
import math
import pprint
from itertools import cycle


class Light(object):
    def __init__(self, ls: object, id: int):
        self.ls = ls
        self.id = id
        self.coords = None
        self.links = set()

    def is_edge(self) -> bool:
        return len(self.links) < 4

    def distance_to_edge(self) -> int:
        distance = 0
        ids_to_check = self.links

        while True:
            distance += 1
            next_ids = set()
            for link_id in ids_to_check:
                light = self.ls.lights[link_id]
                if light.is_edge():
                    return distance
                for id in light.links:
                    next_ids.add(id)
            ids_to_check = next_ids

    def __str__(self):
        return f"{self.id}"

    def __repr__(self):
        return f"Light({self.id})"


class LightingSystem(object):
    def __init__(self):
        self.lights = dict()

    def new_light(self, id: int) -> None:
        new_light = Light(self, id)
        self.lights[id] = new_light

    def add_light(self, id: int, links: list) -> None:
        if id not in self.lights:
            self.new_light(id)
        for link_id in links:
            if link_id not in self.lights:
                self.new_light(link_id)
            self.lights[id].links.add(link_id)
            self.lights[link_id].links.add(id)


if __name__ == "__main__":
    ls = LightingSystem()
    for line in fileinput.input(encoding="utf-8"):
        (id, links) = line.strip().split("-")
        link_ids = [int(x) for x in links.split(",")]
        ls.add_light(int(id), link_ids)

    # Part 1 Solution, ID of Center of Grid
    lights_by_distance = {
        light.id: light.distance_to_edge()
        for light in ls.lights.values()
        if not light.is_edge()
    }

    max_distance = max(lights_by_distance.values())

    max_distance_lights = [
        x for x in lights_by_distance if lights_by_distance[x] == max_distance
    ]

    print(f"Part 1: {max_distance_lights}")

    # Part 2 Solution, Coords of ID 2026
    corners = [light for light in ls.lights.values() if len(light.links) == 2]

    side_length = int(math.sqrt(len(ls.lights)))
    print(f"Side length: {side_length}")

    grid = list()
    for x in range(side_length):
        grid.append([None] * side_length)

    grid[0][0] = corners[1]
    corner_neighbors = [ls.lights[x] for x in grid[0][0].links]
    grid[0][1] = corner_neighbors[0]
    grid[1][0] = corner_neighbors[1]
    placed_lights = set([grid[0][0].id, grid[0][1].id, grid[1][0].id])

    for x in range(side_length - 1):
        for y in range(side_length):
            this = grid[x][y]
            unplaced_links = [
                ls.lights[id] for id in this.links if id not in placed_lights
            ]

            # at origin corner, nothing to do
            if x == 0 and y == 0:
                continue

            # if at start or end of line, should only have one unplaced neighbor
            # and it should go below us
            elif y == 0 or y == side_length - 1:
                grid[x + 1][y] = unplaced_links[0]
                placed_lights.add(unplaced_links[0].id)

            # otherwise, we should have one unplaced_link shared with +1,-1
            # which gets placed in +1,0
            # if we're on row 0, we'll have another unplaced, which goes in 0,+1
            else:
                lower_left = grid[x + 1][y - 1]
                shared_link = [l for l in unplaced_links if l.id in lower_left.links][0]

                grid[x + 1][y] = shared_link
                placed_lights.add(shared_link.id)
                unplaced_links.remove(shared_link)

                if x == 0:
                    grid[x][y + 1] = unplaced_links[0]
                    placed_lights.add(unplaced_links[0].id)

            if this.id in [1, 2, 3, 2026]:
                print(f"{this.id} is at ({x}, {y})")

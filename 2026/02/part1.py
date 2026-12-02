#!/usr/bin/env python3

import fileinput


class Robot(object):
    def __init__(self, program):
        self.pattern = "roygbv"
        self.program = program
        self.distance = 0

    def run(self):
        stack = list(self.program)
        position = 0
        while stack:
            target = stack.pop(0)
            next_pos = self.pattern.index(target)
            step_distance = 0
            if next_pos <= position:
                # need to wrap around
                step_distance += (len(self.pattern) - position) + next_pos
            else:
                step_distance += next_pos - position
            self.distance += step_distance
            position = next_pos


if __name__ == "__main__":
    for line in fileinput.input(encoding="utf-8"):
        program = line.strip()
        robot = Robot(program)
        robot.run()
        print(robot.distance)

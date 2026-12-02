#!/usr/bin/env python3

import fileinput
import pprint


class Robot(object):
    def __init__(self, program):
        self.pattern = "roygbv"
        self.program = program
        self.distance = 0

    def step_distance(self, position, target):
        next_pos = self.pattern.index(target)

        step_distance = 0
        if next_pos <= position:
            # need to wrap around
            step_distance += (len(self.pattern) - position) + next_pos
        else:
            step_distance += next_pos - position

        return step_distance

    def run(self):
        stack = list(self.program)
        pprint.pprint(stack)
        position = 0
        while stack:
            stack = sorted(
                stack, key=lambda x: self.step_distance(position, x), reverse=True
            )
            pprint.pprint(stack)
            target = stack.pop(0)
            next_pos = self.pattern.index(target)
            step_distance = self.step_distance(position, target)
            self.distance += step_distance
            position = next_pos


if __name__ == "__main__":
    for line in fileinput.input(encoding="utf-8"):
        program = line.strip()
        robot = Robot(program)
        robot.run()
        print(robot.distance)

#!/usr/bin/env python3

import fileinput
import re
from itertools import product


class Barcode(object):
    def __init__(self, barcode):
        self.code = barcode
        self.pattern = re.compile(f"^{barcode.replace('?', '.')}$")

    def test_print(self, instructions) -> bool:
        # print(f"Testing {instructions} against {self.pattern}")
        code_len = len(self.code)
        inst_len = len(instructions)
        output = instructions * ((code_len // inst_len) + 1)
        if self.pattern.search(output[:code_len]):
            return True
        return False

    def printer_instructions(self) -> int:
        colors = set(list(self.code))

        try:
            colors.remove("?")
        except KeyError:
            pass

        if not colors:
            # barcode contained only ?
            return 1
        if len(colors) == 1:
            # only one color
            return 1

        # try every pattern in ascending length til we find one that works
        for length in range(2, len(self.code) + 1):
            for instructions in product(colors, repeat=length):
                if self.test_print("".join(instructions)):
                    return length

        raise


if __name__ == "__main__":
    total_instructions = 0

    for line in fileinput.input(encoding="utf-8"):
        bc = Barcode(line.strip())
        total_instructions += bc.printer_instructions()

    print(total_instructions)

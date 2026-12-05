#!/usr/bin/env python3

import fileinput


class Barcode(object):
    def __init__(self, barcode):
        self.code = barcode

    def test_pattern(self, pattern_length: int) -> bool:
        # Split code into pattern_length strings
        rows = list()
        for offset in range(0, len(self.code), pattern_length):
            rows.append(self.code[offset : offset + pattern_length])

        # Build a set for each offset in the strings, they must all contain
        # the same character or ?
        for x in range(len(rows[0])):
            col_set = set([row[x] for row in rows if x < len(row) and row[x] != "?"])
            if len(col_set) > 1:
                return False

        # If everything passes, pattern succeeds
        return True

    def printer_instructions(self) -> int:
        colors = set(list(self.code.replace("?", "")))
        for pattern_length in range(len(colors), len(self.code) + 1):
            if self.test_pattern(max(pattern_length, 1)):
                return max(pattern_length, 1)
        raise


if __name__ == "__main__":
    total_instructions = 0
    full_string = list()

    for line in fileinput.input(encoding="utf-8"):
        full_string.append(line.strip())
        bc = Barcode(line.strip())
        total_instructions += bc.printer_instructions()

    print(f"Part 1: {total_instructions}")

    full = Barcode("".join(full_string))
    print(f"Part 2: {full.printer_instructions()}")

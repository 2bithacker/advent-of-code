#!/usr/bin/env python3

import fileinput


class Barcode(object):
    def __init__(self, barcode):
        self.code = barcode

    def test_pattern(self, pattern_length: int) -> bool:
        # Split code into n lists of pattern_length characters
        columns = list()
        for x in range(pattern_length):
            columns.append(list())

        for offset in range(0, len(self.code), pattern_length):
            code_slice = list(self.code[offset : offset + pattern_length])
            for x in range(pattern_length):
                try:
                    columns[x].append(code_slice[x])
                except IndexError:
                    break

        # Compare each column to ensure all characters are either the same or ?
        for column in columns:
            col_set = set(column)
            try:
                col_set.remove("?")
            except KeyError:
                pass
            if len(col_set) > 1:
                return False

        # If everything passes, pattern succeeds
        return True

    def printer_instructions(self) -> int:
        colors = set(list(self.code.replace("?", "")))
        for pattern_length in range(len(colors), len(self.code) + 1):
            if self.test_pattern(pattern_length):
                return pattern_length
        raise


if __name__ == "__main__":
    input_lines = list()

    for line in fileinput.input(encoding="utf-8"):
        input_lines.append(line.strip())

    bc = Barcode("".join(input_lines))
    print(bc.printer_instructions())

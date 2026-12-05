#!/usr/bin/env python3

import fileinput
from itertools import product


class Button(object):
    def __init__(self, label: str):
        self.label = label.strip("[]")
        if self.label == "bksp":
            self.press = self.backspace
        elif self.label == "oct":
            self.press = self.octal
        elif "->" in self.label:
            self.press = self.replace
        elif self.label.startswith("/"):
            self.press = self.divide
        elif self.label.startswith("*"):
            self.press = self.multiply
        else:
            self.press = self.digit

    def digit(self, mw: object) -> None:
        if mw.display == "0":
            mw.display = self.label
        else:
            mw.display += self.label

    def multiply(self, mw: object) -> None:
        mw.display = str(int(mw.display) * int(self.label[1:]))

    def divide(self, mw: object) -> None:
        mw.display = str(int(mw.display) // int(self.label[1:]))

    def replace(self, mw: object) -> None:
        (a, b) = self.label.split("->")
        mw.display = mw.display.replace(a, b)

    def octal(self, mw: object) -> None:
        mw.display = oct(int(mw.display))[2:]

    def backspace(self, mw: object) -> None:
        if len(mw.display) == 1:
            mw.reset()
        else:
            mw.display = mw.display[:-1]

    def __str__(self):
        return self.label

    def __repr__(self):
        return f"[{self.label}]"


class Microwave(object):
    def __init__(self, buttons: str):
        self.display = "0"
        self.buttons = [None]
        for label in buttons.split(" "):
            self.buttons.append(Button(label))

    def reset(self) -> None:
        self.display = "0"

    def all_the_buttons(self) -> int:
        products = set()
        for button_sequence in product(self.buttons, repeat=3):
            self.reset()

            for button in button_sequence:
                if button is None:
                    continue
                button.press(self)

            products.add(int(self.display))

        return sum(products)


if __name__ == "__main__":
    for line in fileinput.input(encoding="utf-8"):
        mw = Microwave(line.strip())
        print(mw.all_the_buttons())

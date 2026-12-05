#!/usr/bin/env python3

import fileinput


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

    def digit(self, display: str) -> str:
        if display == "0":
            display = self.label
        else:
            display += self.label
        return display

    def multiply(self, display: str) -> str:
        return str(int(display) * int(self.label[1:]))

    def divide(self, display: str) -> str:
        return str(int(display) // int(self.label[1:]))

    def replace(self, display: str) -> str:
        (a, b) = self.label.split("->")
        return display.replace(a, b)

    def octal(self, display: str) -> str:
        return oct(int(display))[2:]

    def backspace(self, display: str) -> str:
        if len(display) == 1:
            return "0"
        else:
            return display[:-1]

    def __str__(self):
        return self.label

    def __repr__(self):
        return f"[{self.label}]"


class Microwave(object):
    def __init__(self, buttons: str):
        self.buttons = []
        self.results = set()
        for label in buttons.split(" "):
            self.buttons.append(Button(label))

    def all_the_buttons(self) -> None:
        new_results = True
        self.results.add(0)
        while new_results:
            new_results = False
            for display in list(self.results):
                for button in self.buttons:
                    after = button.press(str(display))
                    if len(after) > 4:
                        continue
                    if int(after) in self.results:
                        continue

                    new_results = True
                    self.results.add(int(after))

        return sum(self.results)


if __name__ == "__main__":
    for line in fileinput.input(encoding="utf-8"):
        mw = Microwave(line.strip())
        print(mw.all_the_buttons())

import math
from enum import Enum
import numpy as np

class ButtonType(Enum):
    APPEND = 0
    MULTIPLY = 1
    DIVIDE = 2
    REPLACE = 3
    OCTAL = 4
    BACKSPACE = 5

def parse_buttons(input):
    input = input.removesuffix("\n").split(" ")

    buttons = []

    for button in input:
        if len(button) == 3:
            buttons.append((ButtonType.APPEND, int(button[1])))
        elif button[1] == '*':
            buttons.append((ButtonType.MULTIPLY, int(button[2])))
        elif button[1] == '/':
            buttons.append((ButtonType.DIVIDE, int(button[2])))
        elif button[3] == '>':
            buttons.append((ButtonType.REPLACE, int(button[1]), int(button[4])))
        elif button == "[oct]":
            buttons.append((ButtonType.OCTAL,))
        elif button == "[bksp]":
            buttons.append((ButtonType.BACKSPACE,))

    return buttons


def to_octal(number):
    if number == 0:
        return 0

    octal = []
    while number != 0:
        octal.insert(0, str(number % 8))
        number = number // 8

    return int("".join(octal))

def calculate_reachable(max_presses, buttons):
    current = {0}

    for i in range(max_presses):
        next = set()
        for number in current:
            for button in buttons:
                match button[0]:
                    case ButtonType.APPEND:
                        to_add = number * 10 + button[1]
                        if to_add <= 9999: next.add(to_add)
                    case ButtonType.MULTIPLY:
                        to_add = number * button[1]
                        if to_add <= 9999: next.add(to_add)
                    case ButtonType.DIVIDE:
                        to_add = number // button[1]
                        if to_add <= 9999: next.add(to_add)
                    case ButtonType.REPLACE:
                        to_add = int(str(number).replace(str(button[1]), str(button[2])))
                        if to_add <= 9999: next.add(to_add)
                    case ButtonType.OCTAL:
                        to_add = to_octal(number)
                        if to_add <= 9999: next.add(to_add)
                    case ButtonType.BACKSPACE:
                        to_add = number // 10
                        if to_add <= 9999: next.add(to_add)
        reachable = current.union(next)

        if reachable == current:
            break
        else:
            current = reachable

    return current

file = open("Input.txt").readlines()[0]
# file = open("Test.txt").readlines()[0]

buttons = parse_buttons(file)

print(f"{buttons=}")

reachable = calculate_reachable(3, buttons)
reachable = np.fromiter(reachable, dtype=int)
reachable.sort()

print(f"{reachable=}")
print(f"{np.sum(reachable).item()=}")

all_reachable = calculate_reachable(9999999, buttons)
all_reachable = np.fromiter(all_reachable, dtype=int)
all_reachable.sort()

print(f"{np.sum(all_reachable).item()=}")


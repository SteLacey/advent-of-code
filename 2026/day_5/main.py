from math import floor
from itertools import product

# [*9] [7] [0->2] [*6] [9] [oct] [bksp] [1->9] [/3]
buttons = [
        lambda x: multiply(x, 9),
        lambda x: append(x, 7),
        lambda x: replace(x, 0, 2),
        lambda x: multiply(x, 6),
        lambda x: append(x, 9),
        lambda x: octal(x),
        lambda x: backspace(x),
        lambda x: replace(x, 1, 9),
        lambda x: divide(x, 3),
        lambda x: x
    ]


def multiply(screen: int, a: int) -> int:
    return screen * a

def append(screen: int, a: int) -> int:
    if screen == 0:
        return a
    else:
        return int(str(screen) + str(a))

def divide(screen: int, a: int) -> int:
    return floor(screen / a)

def replace(screen: int, a: int, b: int) -> int:
    return int(str(screen).replace(str(a), str(b)))

def octal(screen: int) -> int:
    oct_string = oct(screen)
    return int(oct_string[2:])

def backspace(screen: int) -> int:
    if screen < 10:
        return 0
    return int(str(screen)[:-1])

def length_guard(delegate, screen, length=4) -> int:
    new_val = delegate(screen)
    if len(str(new_val)) > length:
        return screen
    return new_val


def part_1():
    perms = product(buttons, repeat=3)
    possible_digits = set()
    for p in perms:
        screen = 0
        for b in p[::-1]:
            screen = length_guard(b, screen)
        possible_digits.add(screen)
    print(sum(possible_digits))


def process_buttons(outcomes: set[int]) -> set[int]:
    new_screens = set()
    for o in outcomes:
        for b in buttons:
            new_screens.add(length_guard(b, o))
    if new_screens == outcomes:
        return outcomes
    return process_buttons(new_screens.union(outcomes))

def part_2():
    output = process_buttons({0})
    print(sum(output))

if __name__ == '__main__':
    part_1()
    part_2()

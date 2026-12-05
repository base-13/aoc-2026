from itertools import product
from typing import NoReturn

OCT = "octal"
REP = "replace"
LIT = "literal"
DIV = "division"
MUL = "multiplication"
BAC = "backspace"


def decode_fail(key: str) -> NoReturn:
    raise ValueError(f"Failed to decode key: '{key}'")


def decode(key: str) -> tuple[str, str, str]:
    if len(key) == 1:
        if key.isdigit():
            return LIT, key, ""

        decode_fail(key)
    elif len(key) == 2:
        if key[0] == "*":
            return MUL, key[1], ""
        elif key[0] == "/":
            return DIV, key[1], ""

        decode_fail(key)
    elif len(key) == 3:
        if key == "oct":
            return OCT, "", ""

        decode_fail(key)
    elif len(key) == 4:
        if key == "bksp":
            return BAC, "", ""
        elif key[1:3] == "->":
            if key[0].isdigit() and key[3].isdigit():
                return REP, key[0], key[3]

        decode_fail(key)

    decode_fail(key)


with open("input.txt") as f:
    keys = [decode(key[1:-1]) for key in f.read().split()]


def apply_effect(number: str, op: str, arg1: str, arg2: str) -> str:
    new_number = ""

    if op == OCT:
        new_number = oct(int(number))[2:]
    elif op == BAC:
        if len(number) == 1:
            new_number = "0"
        else:
            new_number = number[:-1]
    elif op == MUL:
        new_number = str(int(number) * int(arg1))
    elif op == DIV:
        new_number = str(int(number) // int(arg1))
    elif op == REP:
        new_number = number.replace(arg1, arg2)
    elif op == LIT:
        if number == "0":
            new_number = arg1
        else:
            new_number = number + arg1

    return new_number


visited_numbers = {0}
stack = ["0"]

while stack:
    number = stack.pop()

    for b in keys:
        new_number = apply_effect(number, *b)

        if len(new_number) > 4:
            continue

        if int(new_number) not in visited_numbers:
            visited_numbers.add(int(new_number))
            stack.append(new_number)

print(sum(visited_numbers))

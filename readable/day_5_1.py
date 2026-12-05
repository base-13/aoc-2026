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

BUTTON_PRESSES = 3

numbers = set()
number = "0"

for n in range(1, BUTTON_PRESSES + 1):
    for bs in product(keys, repeat=n):
        for i, (op, arg1, arg2) in enumerate(bs):
            # first op begin bksp, oct, mul, div are nop
            if i == 0 and op in (BAC, OCT, MUL, DIV):
                continue

            if op == OCT:
                number = oct(int(number))[2:]
            elif op == BAC:
                if len(number) == 1:
                    number = "0"
                else:
                    number = number[:-1]
            elif op == MUL:
                number = str(int(number) * int(arg1))
            elif op == DIV:
                number = str(int(number) // int(arg1))
            elif op == REP:
                number = number.replace(arg1, arg2)
            elif op == LIT:
                if number == "0":
                    number = arg1
                else:
                    number = number + arg1

        numbers.add(int(number))
        number = "0"

print(sum(numbers))

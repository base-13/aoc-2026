from typing import NoReturn

with open("input.txt") as f:
    instructions_raw = f.read().splitlines()

LITERAL = 1
HALF = 2
FROM = 3


def valid_int(s: str) -> bool:
    return s.isdigit() or (s[1:].isdigit() and s[0] in ("+", "-"))


def decode_fail(i: str | None) -> NoReturn:
    raise ValueError(f"Failed to decode: '{i}'")


def decode_instructions(
    instructions_raw: list[str],
) -> dict[str, tuple[int, int, str, str, int]]:
    instructions: dict[str, tuple[int, int, str, str, int]] = {}

    for instruction in instructions_raw:
        t1 = instruction.split(" is at ")
        t2 = instruction.split(" is between ")
        t3 = instruction.split(" is ")

        if len(t1) == 2:
            t4 = t1[1].split(",")

            if len(t4) == 2 and valid_int(t4[0]) and valid_int(t4[1]):
                instructions[t1[0]] = int(t4[0]), int(t4[1]), "", "", LITERAL
            else:
                decode_fail(instruction)
        elif len(t2) == 2:
            t4 = t2[1].split(" and ")

            if len(t4) == 2:
                instructions[t2[0]] = 0, 0, t4[0], t4[1], HALF
            else:
                decode_fail(instruction)
        elif len(t3) == 2:
            t4 = t3[1].split(" from ")
            t5 = t4[0].split(",")

            if len(t4) == 2 and len(t5) == 2 and valid_int(t5[0]) and valid_int(t5[1]):
                instructions[t3[0]] = int(t5[0]), int(t5[1]), t4[1], "", FROM
            else:
                decode_fail(instruction)
        else:
            decode_fail(instruction)

    return instructions


instructions = decode_instructions(instructions_raw)

coords: dict[str, tuple[int, int]] = dict.fromkeys(instructions.keys(), (0, 0))

pending = list(instructions.keys())

while pending:
    for name in pending:
        try:
            coord_info = instructions[name]

            if coord_info[-1] == LITERAL:
                coords[name] = coord_info[:2]

                pending.remove(name)
            elif (
                coord_info[-1] == HALF
                and coord_info[2] not in pending
                and coord_info[3] not in pending
            ):
                p1_coords = coords[coord_info[2]]
                p2_coords = coords[coord_info[3]]
                coords[name] = (
                    (p1_coords[0] + p2_coords[0]) // 2,
                    (p1_coords[1] + p2_coords[1]) // 2,
                )

                pending.remove(name)
            elif coord_info[-1] == FROM and coord_info[2] not in pending:
                px, py = coords[coord_info[2]]
                coords[name] = px + coord_info[0], py + coord_info[1]

                pending.remove(name)
        except:
            instructions.pop(name)
            coords.pop(name)
            pending.remove(name)

print(coords["SHOVEL"])

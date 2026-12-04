# brute force

from itertools import product

with open("input.txt") as f:
    codes = f.read().splitlines()


def shortest_repetition_len(string: str):
    n = len(string)
    pi = [0] * n

    for i in range(1, n):
        j = pi[i - 1]

        while j and string[i] != string[j]:
            j = pi[j - 1]

        if string[i] == string[j]:
            j += 1

        pi[i] = j

    return n - pi[-1]


instructions = "roygbv"
cum_instructions_required = 0

for n, code in enumerate(codes):
    lowest_instructions = len(code)
    wildcards_count = code.count("?")
    new_code = code

    # speed of common cases of all characters being corrupt or only single character being real
    if (
        wildcards_count == lowest_instructions
        or lowest_instructions - wildcards_count == 1
    ):
        cum_instructions_required += 1
        continue

    for possible_wc_replacements in product(instructions, repeat=wildcards_count):
        cur_wildcard_pos = new_code.find("?")

        for i in range(wildcards_count):
            new_code = (
                new_code[:cur_wildcard_pos]
                + possible_wc_replacements[i]
                + new_code[cur_wildcard_pos + 1 :]
            )

            cur_wildcard_pos = new_code.find("?")

        lowest_instructions = min(
            lowest_instructions,
            shortest_repetition_len(new_code),
        )
        new_code = code

    cum_instructions_required += lowest_instructions

print(cum_instructions_required)

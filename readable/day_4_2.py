with open("input.txt") as f:
    code = f.read().replace("\n", "")


n = len(code)

lowest_instructions = n

for k in range(1, n + 1):
    pattern = ["?"] * k
    valid = True

    for i, instr in enumerate(code):
        if instr == "?":
            continue

        j = i % k

        if pattern[j] == "?":
            pattern[j] = instr
        elif pattern[j] != instr:
            valid = False
            break

    if valid:
        lowest_instructions = k
        break

print(lowest_instructions)

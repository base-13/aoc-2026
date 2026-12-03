with open("input.txt") as f:
    side_len = len(f.readline()) - 1
    f.seek(0)

    # # -> 1
    # . -> 0
    grid = [
        int(t.replace("#", "1").replace(".", "0"), 2) for t in f.read().splitlines()
    ]

count = 0
r_diff = 1
for i, r1 in enumerate(grid[:-1]):
    for j, r2 in enumerate(grid[i + 1 :]):
        test = r1 & r2
        mask = (1 << r_diff) + 1
        for k in range(side_len - r_diff):
            if (test & mask).bit_count() == 2:
                count += 1
            mask <<= 1
        r_diff += 1
    r_diff = 1

print(count)

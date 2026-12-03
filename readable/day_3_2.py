with open("input.txt") as f:
    side_len = len(f.readline()) - 1
    f.seek(0)

    # # -> 1
    # . -> 0
    grid = [[int(t == "#") for t in r] for r in f.read().splitlines()]

points = []
for y, r in enumerate(grid):
    for x, c in enumerate(grid):
        if grid[y][x]:
            points.append((x, y))


def get_sq(tilt, point1, point2):
    dx = point2[0] - point1[0]
    dy = point2[1] - point1[1]

    if dx == dy == 0:
        return

    c = (point1[0] - tilt * dy, point1[1] + tilt * dx)
    d = (point2[0] - tilt * dy, point2[1] + tilt * dx)

    if c in points and d in points:
        return tuple(sorted((point1, point2, c, d)))


squares = set()
for x1, y1 in points:
    for x2, y2 in points:
        p1 = x1, y1
        p2 = x2, y2

        squares.add(get_sq(1, p1, p2))
        squares.add(get_sq(-1, p1, p2))

print(len(squares - {None}))

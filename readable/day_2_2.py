with open("input.txt") as f:
    program = f.read()

waypoint_pointers = {
    "r": 0,
    "v": 0,
    "b": 0,
    "g": 0,
    "y": 0,
    "o": 0,
}
distance_traveled = 0

for waypoint in waypoint_pointers:
    waypoint_pointers[waypoint] = program.count(waypoint)

consequtive_non_zero = 0
for waypoint in waypoint_pointers:
    distance_traveled += waypoint_pointers[waypoint] * 6 - 1
    if waypoint_pointers[waypoint] == 0:
        consequtive_non_zero += 1
    else:
        consequtive_non_zero = 0

distance_traveled += consequtive_non_zero + 1


print(distance_traveled)

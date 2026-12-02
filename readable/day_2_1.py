with open("input.txt") as f:
    program = f.read()

waypoint_pointers = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
}
current_waypoint = 1
distance_traveled = 0

for n in program:
    if current_waypoint == waypoint_pointers[n]:
        distance = 6
    elif current_waypoint < waypoint_pointers[n]:
        distance = waypoint_pointers[n] - current_waypoint
    elif current_waypoint > waypoint_pointers[n]:
        distance = 6 - current_waypoint + waypoint_pointers[n]

    current_waypoint = waypoint_pointers[n]
    distance_traveled += distance

print(distance_traveled)

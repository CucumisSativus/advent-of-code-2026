import sys


waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

def waypoint_per_position(position: int):
    return waypoints[position % len(waypoints)]

with open(sys.argv[1], 'r') as input:
    program = input.read().strip()

    print(f"program {program}")
    distance = 0
    obtained_waypoint = waypoint_per_position(distance)
    found = False


    for expected_next_waypoint in program:
        while not found:
            distance += 1
            obtained_waypoint = waypoint_per_position(distance)

            print(f"expected next waypoint {expected_next_waypoint} obtained waypoint {obtained_waypoint}, distance {distance}")
            found = obtained_waypoint == expected_next_waypoint
        found = False

    print(distance)

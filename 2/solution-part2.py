import functools
from itertools import accumulate
import sys


waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

def waypoint_per_position(position: int):
    return waypoints[position % len(waypoints)]


def distance_between_points(p1: str, p2: str) -> int:
    start = waypoints.index(p1)
    distance = 1

    while el := waypoint_per_position(start + distance):
        if el == p2:
            break
        distance += 1
    print(f"distance between points {p1} {p2} distance = {distance}")
    return distance

def compare_distances(p1: str, p2: str) -> int:
    distance_p1_p2 = distance_between_points(p1, p2)
    distance_p2_p1 = distance_between_points(p2, p1)

    return distance_p1_p2 - distance_p2_p1

def sort_program(program: str) -> str:
    iterable_probram = list(program)
    first = min(program, key=lambda k: waypoints.index(k))

    iterable_probram.remove(first)

    sorted_program = [first]

    while len(iterable_probram) != 0:
        current_elemtn = sorted_program[-1]

        furthest_element = max(iterable_probram, key= lambda p: distance_between_points(current_elemtn, p))
        sorted_program.append(furthest_element)
        iterable_probram.remove(furthest_element)
    return "".join(sorted_program)

with open(sys.argv[1], 'r') as input:
    program = input.read().strip()

    program = sort_program(program)
    print(f"program {program}")
    distance = 0
    obtained_waypoint = waypoint_per_position(distance)
    found = False


    for expected_next_waypoint in program:
        while not found:
            distance += 1
            obtained_waypoint = waypoint_per_position(distance)

            # print(f"expected next waypoint {expected_next_waypoint} obtained waypoint {obtained_waypoint}, distance {distance}")
            found = obtained_waypoint == expected_next_waypoint
        found = False

    print(distance)

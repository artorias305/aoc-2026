#!/usr/bin/env python

PATTERN = "roygbv"

def get_distance(instruction: str, target: str) -> int:
    current = PATTERN.index(instruction)
    dest = PATTERN.index(target)

    dist = (dest - current) % len(PATTERN)

    return dist if dist != 0 else 6

def best_path(program: str) -> str:
    path = ""
    current = "r"

    remaining = list(program.strip())

    while remaining:
        best = None
        best_dist = -1

        for c in remaining:
            dist = get_distance(current, c)

            if dist > best_dist:
                best_dist = dist
                best = c

        path += best
        current = best
        remaining.remove(best)

    return path

def total_distance(path: str) -> int:
    current = "r"
    total = 0

    for instruction in path:
        total += get_distance(current, instruction)
        current = instruction

    return total

with open("day2/input.txt") as fp:
    program = fp.read()

path = best_path(program)
print(path)
print(total_distance(path))
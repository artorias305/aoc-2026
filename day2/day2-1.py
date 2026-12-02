#!/usr/bin/env python

PATTERN = "roygbv"

def total_distance(program: str) -> int:
    pos = 0
    distance = 0

    for target in program.strip():
        idx = PATTERN.index(target)
        step = ((idx - pos - 1) % 6) + 1
        distance += step
        pos = idx

    return distance

with open("input.txt") as fp:
    program = fp.read()

print(total_distance(program))

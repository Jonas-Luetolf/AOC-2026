from utils.helper import *

from collections import Counter
from enum import Enum


INPUT_FILE = "inp.txt"


class Positions(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5


def part1(inp_lines:list) -> int:
    curr = Positions.r
    dist = 0

    for next in inp_lines:
        dist += ((Positions[next].value - curr.value) % 6 or 6)
        curr = Positions[next]

    return dist


def part2(inp_lines:list) -> int:
    freqs = Counter(inp_lines)
    curr = Positions.r
    dist = 0

    while len(freqs):
        possible = []

        for next in freqs:
            possible.append((next, ((Positions[next].value - curr.value) % 6 or 6)))

        next, move = max(possible, key=lambda x: x[1])
        
        freqs[next] -= 1
        if freqs[next] == 0:
            del freqs[next]

        curr = Positions[next]
        dist += move

    return dist


inp = list(read_inp(INPUT_FILE)[0])

print(f"Part1: {part1(inp)}")
print(f"Part2: {part2(inp)}")

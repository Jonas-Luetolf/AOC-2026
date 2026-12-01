from utils.helper import *
from collections import defaultdict


INPUT_FILE = "inp.txt"


def part1(inp_lines:list) -> str:
    freqs = defaultdict(int)

    for num in inp_lines:
        freqs[num] += 1

    freqs_pair = [tuple(item) for item in freqs.items()]
    freqs_pair = sorted(freqs_pair, key=lambda item: item[1], reverse=True)
    
    return freqs_pair[0][0] * freqs_pair[1][0] * freqs_pair[2][0]

def part2(inp_lines:list) -> str:
    freqs = defaultdict(int)

    for num in inp_lines:
        freqs[num] += 1

    freqs_pair = [tuple(item) for item in freqs.items()]
    freqs_pair = sorted(freqs_pair, key=lambda item: item[1])
    
    return freqs_pair[0][0] * freqs_pair[1][0] * freqs_pair[2][0]


inp = read_inp(INPUT_FILE, int)

print(f"Part1: {part1(inp)}")
print(f"Part2: {part2(inp)}")

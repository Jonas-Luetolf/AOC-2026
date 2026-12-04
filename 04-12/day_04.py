from utils.helper import *


INPUT_FILE = "inp.txt"


def check_cycle(code: str, c_length: int) -> bool:
    cycle = [None] * c_length

    for i, char in enumerate(code):
        pos = i % c_length

        if char == "?":
            continue

        if cycle[pos] is None:
            cycle[pos] = char

        elif cycle[pos] != char:
            return False

    return True


def get_cycle_length(code: str) -> int:
    for cycle_length in range(1, len(code)):
        if check_cycle(code, cycle_length):
            return cycle_length

    return len(code)


def part1(inp_lines:list) -> str:
    instruction_count = 0

    for code in inp_lines:
        instruction_count += get_cycle_length(code)

    return instruction_count

def part2(inp_lines:list) -> str:
    return part1(["".join(inp_lines)])

inp = read_inp(INPUT_FILE)

print(f"Part1: {part1(inp)}")
print(f"Part2: {part2(inp)}")

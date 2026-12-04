from aocd.models import Puzzle as AocPuzzle
from collections import Counter
from collections import Counter

YEAR, DAY = 2026, 4

def build_line_with_sequence(line: str, sequence: str) -> str:
    div, rest = divmod(len(line), len(sequence))
    built_line = sequence * div + sequence[:rest]
    return built_line

def match_sequence(line: str, sequence: str) -> bool:
    built_line = build_line_with_sequence(line, sequence)
    return all(
        expected == "?" or expected == actual
        for expected, actual in zip(line, built_line)
    )

def construct_sequence(line: str, length: int) -> str:
    seq = line[:length]
    if "?" not in seq:
        return seq
    for index, char in enumerate(seq):
        if char == "?":
            # find the next non- ? char in the line at positions that are index + n*length
            for n in range(index, len(line), length):
                if line[n] != "?":
                    seq = seq[:index] + line[n] + seq[index + 1 :]
                    break
    return seq


def part1(data: str) -> int:
    lines = data.splitlines()
    result = 0
    for line in lines:
        for l in range(1, len(line)+1):
            seq = construct_sequence(line, l)
            if match_sequence(line, seq):
                result += l
                break
    return result


def part2(data: str) -> int:
    lines = data.splitlines()
    combined = "".join(lines)
    return part1(combined)


if __name__ == "__main__":
    puzzle = AocPuzzle(year=YEAR, day=DAY)
    print(part1(puzzle.input_data))
    print(part2(puzzle.input_data))

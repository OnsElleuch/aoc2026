from aocd.models import Puzzle as AocPuzzle
from collections import Counter

YEAR, DAY = 2026, 1


def part1(data: str) -> int:
    numbers = [int(x) for x in data.splitlines()]
    inventory = Counter(numbers)
    result = 1
    for numb, _ in inventory.most_common(3):
        result *= numb
    return result


def part2(data: str) -> int:
    numbers = [int(x) for x in data.splitlines()]
    inventory = Counter(numbers)
    result = 1
    for numb, _ in inventory.most_common()[-3:]:
        result *= numb
    return result


if __name__ == "__main__":
    puzzle = AocPuzzle(year=YEAR, day=DAY)
    print(part1(puzzle.input_data))
    print(part2(puzzle.input_data))

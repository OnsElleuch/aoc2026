from aocd.models import Puzzle as AocPuzzle
from collections import Counter
from collections import Counter

YEAR, DAY = 2026, 2


def part1(data: str) -> int:
    waypoint = ["r", "o", "y", "g", "b", "v"]
    letters = list(data)
    input = waypoint[1:]
    distance=0
    for letter in letters:
        if letter in input:
            position = input.index(letter)
            distance += position+1
            input = input[position+1:]
        else:
            distance += len(input)
            input = waypoint
            position = input.index(letter)
            distance += position + 1
            input = input[position + 1 :]
    return distance


def part2(data: str) -> int:
    letters = list(data)
    letters_count = dict(Counter(letters))
    new_program = ""
    for letter in ["r", "v", "b", "g", "y", "o"]:
        new_program = new_program+letter*letters_count.get(letter, 0)
    return part1(new_program)


if __name__ == "__main__":
    puzzle = AocPuzzle(year=YEAR, day=DAY)
    print(part1(puzzle.input_data))
    print(part2(puzzle.input_data))

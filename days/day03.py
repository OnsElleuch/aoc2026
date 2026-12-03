from aocd.models import Puzzle as AocPuzzle
from collections import Counter
from collections import Counter

YEAR, DAY = 2026, 3



def find_square(coordinates: tuple[int, int], distance: int, lines: list[str]) -> bool:
    try:
        line = lines[coordinates[1]+distance]
    except IndexError:
        return False
    # Check if the character at the same x-coordinate is also a "#"
    if line[coordinates[0]] == "#":
        # Check if the character at the x-coordinate + distance is also a "#"
        if line[coordinates[0] + distance] == "#":
            return True
    return False

def check_point_before_point_a(point_a_coordinates: tuple[int, int], point_b_coordinates: tuple[int, int]) -> bool:
    # Skip if point B is before point A in the grid (to avoid double counting)
    if point_b_coordinates[1] < point_a_coordinates[1] or (point_b_coordinates[1] == point_a_coordinates[1] and point_b_coordinates[0] < point_a_coordinates[0]):
        return True
    return False

def find_rotated_square(point_a_coordinates: tuple[int, int], point_b_coordinates: tuple[int, int], lines: list[str]) -> bool:
    vectorAB = (point_b_coordinates[0] - point_a_coordinates[0], point_b_coordinates[1] - point_a_coordinates[1])
    # print(f"Vector from A{point_a_coordinates} to B{point_b_coordinates} is {vectorAB}")
    point_c_coordinates = (point_a_coordinates[0] - vectorAB[1], point_a_coordinates[1] + vectorAB[0])
    if point_c_coordinates[0] < 0 or point_c_coordinates[1] < 0:
        return False
    # print(f"Calculated point C coordinates: {point_c_coordinates}")
    point_d_coordinates = (point_b_coordinates[0] - vectorAB[1], point_b_coordinates[1] + vectorAB[0])
    if point_d_coordinates[0] < 0 or point_d_coordinates[1] < 0:
        return False
    # print(f"Calculated point D coordinates: {point_d_coordinates}")
    # skip if point C or D before A in the grid (to avoid double counting)
    if check_point_before_point_a(point_a_coordinates, point_c_coordinates) or check_point_before_point_a(point_a_coordinates, point_d_coordinates):
        # print(f"Points C{point_c_coordinates} or D{point_d_coordinates} are before A{point_a_coordinates}, skipping to avoid double counting.")
        return False
    try:

        if lines[point_c_coordinates[1]][point_c_coordinates[0]] == "#" and lines[point_d_coordinates[1]][point_d_coordinates[0]] == "#":
            # print(f"Found rotated square: A{point_a_coordinates}, B{point_b_coordinates}, C{point_c_coordinates}, D{point_d_coordinates}")
            return True
        # print(f"Points C{point_c_coordinates} or D{point_d_coordinates} are not '#', no rotated square found.")
    except IndexError:
        # print(f"Points C{point_c_coordinates} or D{point_d_coordinates} are out of bounds, no rotated square found.")
        return False



def part1(data: str) -> int:
    lines = data.splitlines()
    result = 0

    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char == "#":
                coordinates = (x, y)
                # Find the next "#" in the same line
                for next_x in range(x + 1, len(line)):
                    if line[next_x] == "#":
                        # Check whether they form a square
                        distance = next_x - x
                        if find_square(coordinates, distance, lines):
                            result += 1
    return result


def part2(data: str) -> int:
#     data = """#######
# #######
# #######
# #######
# #######
# #######
# #######"""
    lines = data.splitlines()
    result = 0

    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char == "#":
                point_a_coordinates = (x, y)
                # print(f"Found point A at {point_a_coordinates}")
                # Find the next "#" in the grid
                for next_y, next_line in enumerate(lines):
                    for next_x, next_char in enumerate(next_line):
                        if next_char == "#":
                            point_b_coordinates = (next_x, next_y)
                            # print(f"Found point B at {point_b_coordinates}")
                            # Skip if point B is the same as point A
                            if point_b_coordinates == point_a_coordinates:
                                continue
                            # Skip if point B is before point A in the grid (to avoid double counting)
                            if check_point_before_point_a(point_a_coordinates, point_b_coordinates):
                                continue
                            # Check whether they form a rotated square
                            # print(f"Checking points A{point_a_coordinates} and B{point_b_coordinates} for rotated square")
                            if find_rotated_square(point_a_coordinates, point_b_coordinates, lines):
                                result += 1

    return result


if __name__ == "__main__":
    puzzle = AocPuzzle(year=YEAR, day=DAY)
    print(part1(puzzle.input_data))
    print(part2(puzzle.input_data))

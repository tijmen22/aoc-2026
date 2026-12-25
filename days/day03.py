import pytest
import re
import itertools
import math

SAMPLE_1_PART_1 = """\
#...#
.....
.....
.....
#...#
"""

SAMPLE_2_PART_1 = """\
.#..#
.....
.....
.#..#
.....
"""

SAMPLE_3_PART_1 = """\
.....
.....
.##..
.##..
.....
"""

SAMPLE_4_PART_1 = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""

SAMPLE_5_PART_1 = """\
#..#
.##.
.##.
#..#
"""

SAMPLE_6_PART_1 = """\
#...#
.....
..#.#
.....
#.#.#
"""

SAMPLE_7_PART_1 = """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""

SAMPLE_8_PART_1 = """\
.##..
.##.#
.....
#.##.
..##.
"""

SAMPLE_9_PART_1 = """\
#.#.#
.....
#.#.#
.....
#.#.#
"""

SAMPLE_10_PART_1 = """\
#####
#####
#####
#####
#####
"""

SAMPLE_PART2 = None


def x(location):
    return location[0]


def y(location):
    return location[1]


def add_y(location, v):
    x, y = location
    return (x, y + v)


def tree_locations(tree_map: str):
    return [(m.start(), y)
            for y, line in enumerate(tree_map.splitlines())
            for m in re.finditer("#", line)]


def lines_of_trees(tree_locations: list):
    return [
        [tree for tree in group]
        for _key, group in itertools.groupby(tree_locations, y) 
    ]


def pairs(line_of_trees: list[tuple[int, int]]):
    return itertools.combinations(line_of_trees, 2)


def quartets(trees: list[tuple[int, int]]):
    return itertools.combinations(trees, 3)


def distance(pair) -> float:
    location_a, location_b = pair

    return math.dist(location_a, location_b)


def is_square(pair, all_trees) -> bool:
    location_a, location_b = pair
    d = distance(pair)
    bottom_a = add_y(location_a, d)
    bottom_b = add_y(location_b, d)
    return bottom_a in all_trees and bottom_b in all_trees

def other_corners_int(diagonal_pair):
    (xa, ya), (xc, yc) = diagonal_pair
    dx, dy = xc - xa, yc - ya
    sx, sy = xa + xc, ya + yc
    if (sx - dy) % 2:                 # corners fall between grid points
        return None
    return ((sx - dy) // 2, (sy + dx) // 2), ((sx + dy) // 2, (sy - dx) // 2)

def is_square_all_rotations(pair, all_trees) -> bool:
    other_corners = other_corners_int(pair)

    if not other_corners:
        return False

    return all([corner in all_trees for corner in other_corners])


def part1(text: str):
    all_trees = (tree_locations(text))
    all_pairs = itertools.chain.from_iterable(
        pairs(line) for line in lines_of_trees(all_trees)
    )

    return sum(is_square(pair, all_trees) for pair in all_pairs)


def part2(text: str):
    all_trees = (tree_locations(text))

    return sum(is_square_all_rotations(pair, all_trees) for pair in itertools.combinations(all_trees, 2)) / 2


def test_part1():
    assert tree_locations(SAMPLE_1_PART_1.removesuffix("\n")) == [(0, 0), (4, 0), (0, 4), (4, 4)]

    assert list(lines_of_trees(tree_locations(SAMPLE_1_PART_1.removesuffix("\n")))) == [
        [(0, 0), (4, 0)],
        [(0, 4), (4, 4)]
    ]

    assert list(pairs([(0, 0), (4, 0)])) == [((0, 0), (4, 0))]
    assert list(pairs([(0, 0), (4, 0), (5, 0)])) == [((0, 0), (4, 0)), ((0, 0), (5, 0)), ((4, 0), (5, 0))]

    assert distance(((0, 0), (5, 0))) == 5
    assert distance(((3, 0), (5, 0))) == 2

    assert is_square(((0, 0), (5, 0)), [(0, 0), (0, 5), (5, 0), (5, 5)]) == True
    assert is_square(((0, 0), (5, 0)), [(0, 0), (5, 0), (5, 5)]) == False

    assert part1(SAMPLE_1_PART_1.removesuffix("\n")) == 1
    assert part1(SAMPLE_2_PART_1.removesuffix("\n")) == 1
    assert part1(SAMPLE_3_PART_1.removesuffix("\n")) == 1
    assert part1(SAMPLE_4_PART_1.removesuffix("\n")) == 1
    assert part1(SAMPLE_5_PART_1.removesuffix("\n")) == 2
    assert part1(SAMPLE_6_PART_1.removesuffix("\n")) == 2
    assert part1(SAMPLE_7_PART_1.removesuffix("\n")) == 2
    assert part1(SAMPLE_8_PART_1.removesuffix("\n")) == 2
    assert part1(SAMPLE_9_PART_1.removesuffix("\n")) == 5
    assert part1(SAMPLE_10_PART_1.removesuffix("\n")) == 30

SAMPLE_2_PART_2 = """\
.#...
....#
.....
#....
...#.
"""

SAMPLE_2_PART_5 = """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""

SAMPLE_2_PART_7 = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""

SAMPLE_2_PART_8 = """\
#######
#######
#######
#######
#######
#######
#######
"""

@pytest.mark.skipif(SAMPLE_2_PART_2 is None, reason="fill in SAMPLE and SAMPLE_PART2")
def test_part2():
    assert is_square_all_rotations(((0, 0), (5, 0)), [(0, 0), (0, 5), (5, 0), (5, 5)]) == False
    assert is_square_all_rotations(((0, 0), (5, 5)), [(0, 0), (0, 5), (5, 0), (5, 5)]) == True
    assert is_square_all_rotations(((0, 5), (5, 0)), [(0, 0), (0, 5), (5, 0), (5, 5)]) == True

    assert part2(SAMPLE_2_PART_2.removesuffix("\n")) == 1
    assert part2(SAMPLE_2_PART_5.removesuffix("\n")) == 6
    assert part2(SAMPLE_2_PART_7.removesuffix("\n")) == 5
    assert part2(SAMPLE_2_PART_8.removesuffix("\n")) == 196

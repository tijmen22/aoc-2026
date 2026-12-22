import pytest
import re
import functools
import itertools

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


def distance(pair):
    location_a, location_b = pair
    return x(location_b) - x(location_a)


def is_square(pair, all_trees) -> bool:
    location_a, location_b = pair
    d = distance(pair)
    bottom_a = add_y(location_a, d)
    bottom_b = add_y(location_b, d)
    return bottom_a in all_trees and bottom_b in all_trees


def part1(text: str):
    all_trees = (tree_locations(text))
    all_pairs = itertools.chain.from_iterable(
        pairs(line) for line in lines_of_trees(all_trees)
    )

    return sum(is_square(pair, all_trees) for pair in all_pairs)


def part2(text: str):
    ...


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


@pytest.mark.skipif(SAMPLE_PART2 is None, reason="fill in SAMPLE and SAMPLE_PART2")
def test_part2():
    assert part2(SAMPLE.removesuffix("\n")) == SAMPLE_PART2

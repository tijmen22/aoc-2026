import pytest
import itertools
import functools
import operator

SAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
SAMPLE_PART1 = 186276
SAMPLE_PART2 = 193050


def _container_id(container_group):
    return int(container_group[0])

def part1(text: str):
    containers = text.split("\n")
    grouped_containers = (list(g) for _k, g in itertools.groupby(sorted(containers)))
    most_common_container_ids = [_container_id(containers) for containers in 
                                 sorted(grouped_containers, key=len, reverse=True)][0:3]
    return functools.reduce(operator.mul, most_common_container_ids)


def part2(text: str):
    containers = text.split("\n")
    grouped_containers = (list(g) for _k, g in itertools.groupby(sorted(containers)))
    most_common_container_ids = [_container_id(containers) for containers in 
                                 sorted(grouped_containers, key=len)][0:3]
    return functools.reduce(operator.mul, most_common_container_ids)


@pytest.mark.skipif(SAMPLE_PART1 is None, reason="fill in SAMPLE and SAMPLE_PART1")
def test_part1():
    assert part1(SAMPLE.removesuffix("\n")) == SAMPLE_PART1


@pytest.mark.skipif(SAMPLE_PART2 is None, reason="fill in SAMPLE and SAMPLE_PART2")
def test_part2():
    assert part2(SAMPLE.removesuffix("\n")) == SAMPLE_PART2

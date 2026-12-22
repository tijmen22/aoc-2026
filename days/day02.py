import pytest
import functools
import operator
import sys

sys.setrecursionlimit(5000)  


SAMPLE = "roygbv" 

SAMPLE_PART1 = 16
SAMPLE_PART2 = 32

def distance(position: int, instruction: str):
    start_index = operator.mod(position, len(SAMPLE))
    distance = SAMPLE[start_index:].find(instruction, 1) 

    # Reached end of WAYPOINTS_PATTERN, start from beginning
    if distance == -1:
        distance = SAMPLE.find(instruction) + len(SAMPLE[start_index:]) 

    # print(f'from: {WAYPOINTS_PATTERN[start_index]}, to: {instruction}, start index: {start_index}, distance: {distance}')

    return distance 


def follow_instruction(distances: list[int], instruction: str):
    return [*distances] + [distance(sum(distances), instruction)]


def total_distance(program: str):
    return sum(functools.reduce(follow_instruction, program, []))


def part1(program: str):
    return total_distance(program)


def build_optimal_instruction_mapping():
    return {
        _from: {distance(index, _to): _to for _to in SAMPLE}
        for index, _from in enumerate(SAMPLE)
    }


def best_instruction(optimal_instruction_mapping, instruction, unranked, score = None):
    if not score:
        score = max(optimal_instruction_mapping[instruction].keys())

    next = optimal_instruction_mapping[instruction].get(score)
    if next in unranked:
        return next
    else:
        return best_instruction(optimal_instruction_mapping, instruction, unranked, score - 1)


def rank_instructions(instruction_mapping, ranked, unranked):

    if not unranked:
        return ranked

    best = best_instruction(
        instruction_mapping,
        ranked[-1],
        [
            instruction
            for instruction in unranked
        ],
        len(SAMPLE),
    )

    return rank_instructions(instruction_mapping, [*ranked] + [best], [x for i, x in enumerate(unranked)
                                                                       if i != unranked.index(best)])


def part2(program: str):
    instruction_mapping = build_optimal_instruction_mapping()
    ranked_instructions = rank_instructions(instruction_mapping, ["r"], list(program)[1:])
    
    return total_distance("".join(ranked_instructions))

def test_part1():
    assert part1("obbvb") == 16
    assert part1("roygbv") == 11
    assert part1("vvvvvv") == 35
    assert part1("vbgyor") == 30


@pytest.mark.skipif(SAMPLE_PART2 is None, reason="fill in SAMPLE and SAMPLE_PART2")
def test_part2():
    instruction_mapping = build_optimal_instruction_mapping()
    assert instruction_mapping['r'] == {1: "o", 2: "y", 3: "g", 4: "b", 5: "v", 6: "r"}
    assert best_instruction(instruction_mapping, "r", ["o", "y", "g", "b", "v"]) == "v"
    assert best_instruction(instruction_mapping, "r", ["o", "y", "g", "b", "v", "r"]) == "r"

    assert best_instruction(instruction_mapping, "r", ["y", "b", "r", "y", "b"]) == "r"
    assert rank_instructions(instruction_mapping, ["r"], ["y", "b", "r", "y", "b"]) == ["r", "r", "b", "b", "y", "y"]

    assert part2("rybryb") == SAMPLE_PART2
    assert part2("vrvbvg") == 33
    assert part2("groovyyoyo") == 55
    assert part2("roygbvroygbvroygbv") == 103

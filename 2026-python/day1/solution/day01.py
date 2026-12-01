"""
Advent of Code 2026 - Day 1
"""
from pathlib import Path
from aoc_template import BaseSolution, parse_ints
from collections import Counter
from math import prod


class Solution(BaseSolution):
    """Solution for Day 1."""

    def parse_input(self, input_text: str):
        """Parse the input."""
        return parse_ints(input_text)

    def part1(self):
        """Solve part 1."""
        container_ids = parse_ints(self.input_text)
        popularity = Counter(container_ids)
        top_three = [key for key, val in popularity.most_common(3)]
        return prod(top_three)

    def part2(self):
        """Solve part 2."""
        container_ids = parse_ints(self.input_text)
        popularity = Counter(container_ids)
        bottom_three = [key for key, val in popularity.most_common()[-3:]]
        return prod(bottom_three)


if __name__ == "__main__":
    solution = Solution.from_file(Path(__file__).parent / "input.txt")
    solution.display_description()
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

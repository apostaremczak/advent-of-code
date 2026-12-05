"""
Advent of Code 2026 - Day 2
"""
from collections import Counter
from pathlib import Path
from aoc_template import BaseSolution, parse_lines


class Solution(BaseSolution):
    """Solution for Day 2."""
    WAYPOINT_ORDER = "roygbv"
    WAYPOINT_POSITIONS = {
        waypoint: i for i, waypoint in enumerate(WAYPOINT_ORDER)
    }

    def parse_input(self, input_text: str) -> list[str]:
        """Parse the input."""
        return [char for line in parse_lines(input_text) for char in line]

    def total_travel_distance(self, instructions):
        current_position = 0
        travelled_distance = 0
        for instruction in instructions:
            next_position = self.WAYPOINT_POSITIONS[instruction]
            if next_position > current_position:
                travelled_distance += next_position - current_position
            else:
                travelled_distance += 6 - (current_position - next_position)
            current_position = next_position
        return travelled_distance

    def part1(self):
        """Solve part 1."""
        instructions = self.parse_input(self.input_text)
        return self.total_travel_distance(instructions)

    def part2(self):
        """Solve part 2."""
        freq = Counter(self.parse_input(self.input_text))
        maximum_distance_order = "r" + self.WAYPOINT_ORDER[1:][::-1]
        rearranged_instructions = [
            *[waypoint] * freq.get(waypoint, 0)
            for waypoint in maximum_distance_order
        ]
        return self.total_travel_distance(rearranged_instructions)


if __name__ == "__main__":
    solution = Solution.from_file(Path(__file__).parent / "input.txt")
    solution.display_description()
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

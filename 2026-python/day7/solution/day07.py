"""
Advent of Code 2026 - Day 7
"""
import re

import z3
from pathlib import Path
from aoc_template import BaseSolution, parse_lines


def solve_for(search_point: str, instructions: list[str]) -> str:
    solver = z3.Solver()

    for instruction in instructions:
        point = instruction.split(" ")[0]
        point_x = z3.Real(f"{point}_x")
        point_y = z3.Real(f"{point}_y")

        direct_location = re.match(r"\w+ is at (\d+),(\d+)", instruction)
        if direct_location:
            x, y = direct_location.groups()
            point_x = z3.Real(f"{point}_x")
            point_y = z3.Real(f"{point}_y")
            solver.add(point_x == int(x), point_y == int(y))
            continue

        relative_location = re.match(r"\w+ is ([+\-]\d+),([+\-]\d+) from (\w+)", instruction)
        if relative_location:
            delta_x, delta_y, reference_point = relative_location.groups()
            reference_x = z3.Real(f"{reference_point}_x")
            reference_y = z3.Real(f"{reference_point}_y")
            solver.add(point_x == reference_x + int(delta_x), point_y == reference_y + int(delta_y))
            continue

        between_location = re.match(r"\w+ is between (\w+) and (\w+)", instruction)
        if between_location:
            first_ref_point, second_ref_point = between_location.groups()
            first_ref_point_x = z3.Real(f"{first_ref_point}_x")
            first_ref_point_y = z3.Real(f"{first_ref_point}_y")
            second_ref_point_x = z3.Real(f"{second_ref_point}_x")
            second_ref_point_y = z3.Real(f"{second_ref_point}_y")
            # x = (x_1 + x_2) / 2 => 2x = x_1 + x_2
            solver.add(2 * point_x == first_ref_point_x + second_ref_point_x, 2 * point_y == first_ref_point_y + second_ref_point_y)
            continue

        raise ValueError(f"Failed to match instruction: {instruction}")

    if solver.check() == z3.sat:
        model = solver.model()
        return f"{model[z3.Real(f"{search_point}_x")].as_long()},{model[z3.Real(f"{search_point}_y")].as_long()}"

    return f"Failed to solve system of equations: got {solver.check()}"


class Solution(BaseSolution):
    """Solution for Day 7."""

    def parse_input(self, input_text: str):
        """Parse the input."""
        return parse_lines(input_text)

    def part1(self):
        """Solve part 1."""
        # Treat instructions as a system of equations
        instructions = self.parse_input(self.input_text)
        return solve_for("SHOVEL", instructions)

    def part2(self):
        """Solve part 2."""
        instructions = self.parse_input(self.input_text)
        return solve_for("X", instructions)


if __name__ == "__main__":
    solution = Solution.from_file(Path(__file__).parent / "input.txt")
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

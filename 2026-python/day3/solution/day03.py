"""
Advent of Code 2026 - Day 3
"""
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
from aoc_template import BaseSolution, parse_grid


@dataclass
class ForestMap:
    tree_positions: set[tuple[int, int]]

    def count_squares(self, allow_rotated: bool = False) -> int:
        square_count = 0

        # For each tree, treat it as the top-left corner of a square
        # Sorting by first coordinate guarantees that row_idx_2 >= row_idx_1
        for top_left, top_right in combinations(sorted(self.tree_positions), 2):
            x1, y1 = top_left
            x2, y2 = top_right

            # If rotation is not allowed, only consider pairs on the same row
            if not allow_rotated and x1 != x2:
                continue

            # Only consider pairs where the second vertex is to the right of the first one
            if y2 <= y1:
                continue

            # Calculate the difference as a vector:
            # delta = [x2, y2] - [x1, y1] = [x2 - x1, y2 - y1];
            # This vector represents a square's side
            # Then, the second side is calculated by rotating the delta 90 deg. clockwise: second_side = [y, -x] = [col_delta, -row_delta]
            row_delta = x2 - x1
            col_delta = y2 - y1

            # Bottom left vertex = top_left + rotated side vector
            bottom_left = (x1 + col_delta, y1 - row_delta)
            # Bottom right vertex = top_right + rotated side vector
            bottom_right = (x2 + col_delta, y2 - row_delta)

            if bottom_left in self.tree_positions and bottom_right in self.tree_positions:
                square_count += 1

        return square_count


class Solution(BaseSolution):
    """Solution for Day 3."""

    def parse_input(self, input_text: str) -> ForestMap:
        """Parse the input."""
        grid = parse_grid(input_text)
        tree_positions =  {
            (row_idx, col_idx)
            for row_idx, line in enumerate(grid)
            for col_idx, char in enumerate(line)
            if char == "#"
        }
        return ForestMap(tree_positions)

    def part1(self):
        """Solve part 1."""
        forest_map = self.parse_input(self.input_text)
        return forest_map.count_squares(allow_rotated=False)

    def part2(self):
        """Solve part 2."""
        forest_map = self.parse_input(self.input_text)
        return forest_map.count_squares(allow_rotated=True)


if __name__ == "__main__":
    solution = Solution.from_file(Path(__file__).parent / "input.txt")
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

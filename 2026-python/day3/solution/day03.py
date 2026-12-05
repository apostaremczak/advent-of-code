"""
Advent of Code 2026 - Day 3
"""
import numpy as np
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
from aoc_template import BaseSolution, parse_grid


@dataclass
class ForestMap:
    tree_positions: set[tuple[int, int]]
    max_row_idx: int
    max_col_idx: int

def rotate_clockwise(vector: np.ndarray):
    return np.array([-vector[1], vector[0]])

def rotate_counter_clockwise(vector: np.ndarray):
    return np.array([vector[1], -vector[0]])

class Solution(BaseSolution):
    """Solution for Day 3."""

    def parse_input(self, input_text: str) -> ForestMap:
        """Parse the input."""
        grid = parse_grid(input_text)
        tree_positions = set()
        for row_idx, line in enumerate(grid):
            for col_idx, char in enumerate(line):
                if char == "#":
                    tree_positions.add((row_idx, col_idx))
        return ForestMap(tree_positions, len(grid) - 1, len(grid[0]) - 1)

    def part1(self):
        """Solve part 1."""
        forest_map = self.parse_input(self.input_text)
        square_count = 0
        for row_idx in range(forest_map.max_row_idx + 1):
            row_trees = set(tree for tree in forest_map.tree_positions if tree[0] == row_idx)
            for first, second in combinations(row_trees, 2):
                side_length = abs(first[1] - second[1])
                third = (row_idx + side_length, first[1])
                fourth = (row_idx + side_length, second[1])
                if third in forest_map.tree_positions and fourth in forest_map.tree_positions:
                    square_count += 1
        return square_count

    def part2(self):
        """Solve part 2."""
        forest_map = self.parse_input(self.input_text)
        squares = set()

        for row_idx in range(forest_map.max_row_idx + 1):
            row_trees = [np.array(tree) for tree in forest_map.tree_positions if tree[0] == row_idx]
            trees_below = [np.array(tree) for tree in forest_map.tree_positions if tree[0] > row_idx]
            for vertex_1 in row_trees:
                # Only consider rotated trees
                vertex_candidates = [t for t in trees_below if vertex_1[1] != t[1]]
                for vertex_2 in vertex_candidates:
                    side_vector = vertex_2 - vertex_1
                    side_rotated_clockwise = rotate_clockwise(side_vector)
                    vertex_candidate_3 = vertex_1 + side_rotated_clockwise
                    vertex_candidate_4 = vertex_2 + side_rotated_clockwise
                    if tuple(vertex_candidate_3) in forest_map.tree_positions and tuple(vertex_candidate_4) in forest_map.tree_positions:
                        vertices: list[tuple[int, int]] = [tuple(vertex_1), tuple(vertex_2), tuple(vertex_candidate_3), tuple(vertex_candidate_4)]
                        squares.add(frozenset(vertices))
                    side_rotated_counter_clockwise = rotate_counter_clockwise(side_vector)
                    vertex_candidate_5 = vertex_1 + side_rotated_counter_clockwise
                    vertex_candidate_6 = vertex_2 + side_rotated_counter_clockwise
                    if tuple(vertex_candidate_5) in forest_map.tree_positions and tuple(vertex_candidate_6) in forest_map.tree_positions:
                        squares.add(frozenset([tuple(vertex_1), tuple(vertex_2), tuple(vertex_candidate_5), tuple(vertex_candidate_6)]))

        return self.part1() + len(squares)


if __name__ == "__main__":
    solution = Solution.from_file(Path(__file__).parent / "input.txt")
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

"""
Advent of Code 2026 - Day 6
"""
from collections import deque
from math import sqrt
from pathlib import Path
from sys import maxsize

import numpy as np

from aoc_template import BaseSolution, parse_lines


def calculate_distance_from(start: str, edges: dict[str, set[str]], distance_limit: int = maxsize) -> dict[str, int]:
    distances = {start: 0}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        distance_from_corner = distances[current]
        neighbor_distance = distance_from_corner + 1
        for neighbor in edges[current]:
            if neighbor not in distances and neighbor_distance <= distance_limit:
                distances[neighbor] = neighbor_distance
                queue.append(neighbor)
    return distances


class Solution(BaseSolution):
    """Solution for Day 6."""

    def parse_input(self, input_text: str) -> dict[str, set[str]]:
        """Parse the input."""
        light_connections = {}
        for instruction in parse_lines(input_text):
            source, targets = instruction.split("-")
            light_connections[source] = light_connections.get(source, set())
            for target in targets.split(","):
                light_connections[source].add(target)
                target_connections = light_connections.get(target, set())
                target_connections.add(source)
                light_connections[target] = target_connections
        return light_connections

    def part1(self):
        """Solve part 1."""
        light_connections = self.parse_input(self.input_text)

        # Identify grid corners: they have only 2 connections
        corners = {source for source, targets in light_connections.items() if len(targets) == 2}

        # Since we're mapping all connections both ways, the grid map contains N^2 nodes (entire grid area), where N is the grid side length
        # N <- number of nodes; the side length would then be N - 1
        # Distance from each corner to the center (in Manhattan distance) will be equal to the side length
        radius = int(sqrt(len(light_connections))) - 1

        # For each corner, traverse the grid and find the diagonal: nodes at radius distance
        nodes_at_radius = {}

        # BFS: look for nodes at max radius distance
        for corner in corners:
            distances = calculate_distance_from(corner, light_connections, radius)
            nodes_at_radius[corner] = {node for node, distance in distances.items() if distance == radius}

        center_node = set.intersection(*nodes_at_radius.values())
        return int(center_node.pop())

    def part2(self):
        """Solve part 2."""
        light_connections = self.parse_input(self.input_text)

        # Identify grid corners: they have only 2 connections
        corners = {source for source, targets in light_connections.items() if len(targets) == 2}
        # Select an arbitrary corner to be the top-left corner with local (0,0) coordinates
        top_left_corner = sorted(corners)[0]

        # Find the distance from the top left corner to all the other nodes
        distances_top_left = calculate_distance_from(top_left_corner, light_connections)

        # Select an adjacent node to be the source of our orientation and place it at (0, N - 1)
        side_length = int(sqrt(len(light_connections))) - 1
        nodes_at_side_length = {node for node, distance in distances_top_left.items() if distance == side_length}
        top_right_corner = sorted(corners.intersection(nodes_at_side_length))[0]

        # Find the distance from the top right corner to each node on the grid
        distances_top_right = calculate_distance_from(top_right_corner, light_connections)

        # Every point on the original grid has coordinates (rows, col)
        # distance_from_top_left = rows + cols
        # distance_from_top_right = rows + (side_length - cols)
        # Representing this as a matrix equation:
        # [[distance_from_top_left], [distance_from_top_right]] = [[1, 1], [1, -1]]*[[rows], [cols]] + [[0], [side_length]]

        # The "oriented" grid will then be a linear transformation of the original grid
        # So the "oriented" coordinates (x, y) will be
        # (x, y) = transformation_matrix * (distance_from_top_left, distance_from_top_right) + translation

        distances_matrix = np.array([
            [distances_top_left["1"], distances_top_right["1"], 1],
            [distances_top_left["2"], distances_top_right["2"], 1],
            [distances_top_left["3"], distances_top_right["3"], 1]
        ])

        elves_coordinates = np.array([
            [47, 30],
            [29, 59],
            [56, 35]
        ])

        transformation_matrix = np.linalg.solve(distances_matrix, elves_coordinates)
        distances_2026 = np.array([
            [distances_top_left["2026"], distances_top_right["2026"], 1]
        ])
        elves_2026 = distances_2026 @ transformation_matrix
        representation = f"{round(elves_2026[0][0])},{round(elves_2026[0][1])}"

        return representation


if __name__ == "__main__":
    solution = Solution.from_file(Path(__file__).parent / "input.txt")
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

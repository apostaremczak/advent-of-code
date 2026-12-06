"""
Advent of Code 2026 - Day 6
"""
from collections import deque
from math import sqrt
from pathlib import Path
from aoc_template import BaseSolution, parse_lines


class Solution(BaseSolution):
    """Solution for Day 6."""

    def parse_input(self, input_text: str):
        """Parse the input."""
        return parse_lines(input_text)

    def part1(self):
        """Solve part 1."""
        light_connections = {}
        for instruction in self.parse_input(self.input_text):
            source, targets = instruction.split("-")
            light_connections[source] = light_connections.get(source, set())
            for target in targets.split(","):
                light_connections[source].add(target)
                target_connections = light_connections.get(target, set())
                target_connections.add(source)
                light_connections[target] = target_connections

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
            distances = {corner: 0}
            queue = deque([corner])
            while queue:
                current = queue.popleft()
                distance_from_corner = distances[current]
                neighbor_distance = distance_from_corner + 1
                for neighbor in light_connections[current]:
                    if neighbor_distance <= radius and neighbor not in distances:
                        distances[neighbor] = neighbor_distance
                        queue.append(neighbor)

            nodes_at_radius[corner] = {node for node, distance in distances.items() if distance == radius}

        center_node = set.intersection(*nodes_at_radius.values())
        return int(center_node.pop())


    def part2(self):
        """Solve part 2."""
        # TODO: Implement part 2
        pass


if __name__ == "__main__":
    solution = Solution.from_file(Path(__file__).parent / "input.txt")
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

"""
Advent of Code 2026 - Day 4
"""
from pathlib import Path
from aoc_template import BaseSolution, parse_lines


def find_min_period_length(barcode: str) -> int:
    for period_length in range(1, len(barcode) + 1):
        # Group characters by index modulo period length
        # For i in range(period_length), find all the distinct characters at positions barcode[i % period_length]
        # For each group, the number of distinct characters (minus "?") must be 1 for the group to be valid
        if all([
            len(set(barcode[index_group::period_length]) - {"?"}) <= 1
            for index_group in range(period_length)
        ]):
            return period_length

    return len(barcode)


class Solution(BaseSolution):
    """Solution for Day 4."""

    def parse_input(self, input_text: str):
        """Parse the input."""
        return parse_lines(input_text)

    def part1(self):
        """Solve part 1."""
        barcodes = self.parse_input(self.input_text)
        period_lengths = [
            find_min_period_length(barcode)
            for barcode in barcodes
        ]
        return sum(period_lengths)

    def part2(self):
        """Solve part 2."""
        barcodes = self.parse_input(self.input_text)
        barcode = "".join(barcodes)
        return find_min_period_length(barcode)


if __name__ == "__main__":
    solution = Solution.from_file(Path(__file__).parent / "input.txt")
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

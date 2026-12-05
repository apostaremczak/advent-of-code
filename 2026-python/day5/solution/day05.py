"""
Advent of Code 2026 - Day 5
"""
from pathlib import Path
from aoc_template import BaseSolution
import re
from collections import deque
from itertools import permutations, combinations_with_replacement


def press_button(button: str, display: int) -> int:
    if button.isdigit():
        display = int(str(display) + button)
    elif button.startswith("*"):
        factor = int(button[1:])
        display *= factor
    elif button.startswith("/"):
        divider = int(button[1:])
        display //= divider
    elif "->" in button:
        original, replacement = button.split("->")
        new_display = str(display).replace(original, replacement)
        display = int(new_display)
    elif button == "oct":
        display = int(str(oct(display).replace("0o", "")))
    elif button == "bksp":
        display //= 10
    else:
        raise ValueError(f"Incorrect button value: '{button}'")
    return display


def press_buttons(buttons: list[str], display: int = 0):
    for button in buttons:
        display = press_button(button, display)
    return display


class Solution(BaseSolution):
    """Solution for Day 5."""

    def parse_input(self, input_text: str) -> list[str]:
        """Parse the input."""
        return [x for x in re.findall(r"\[(\S+)]", input_text)]

    def part1(self):
        """Solve part 1."""
        buttons = self.parse_input(self.input_text)
        reachable_numbers = set()
        for num_buttons in range(4):
            for button_subset in combinations_with_replacement(buttons, num_buttons):
                for permutation in permutations(button_subset):
                    reachable_numbers.add(press_buttons(list(permutation)))
        return sum(reachable_numbers)

    def part2(self):
        """Solve part 2."""
        buttons = self.parse_input(self.input_text)

        # BFS: Start at 0 and examine all the reachable numbers which are at most 9,999
        reachable_numbers = {0}
        queue = deque([0])
        while queue:
            current_display = queue.popleft()
            for button in buttons:
                next_display = press_button(button, current_display)
                if next_display < 10_000 and next_display not in reachable_numbers:
                    reachable_numbers.add(next_display)
                    queue.append(next_display)

        return sum(reachable_numbers)


if __name__ == "__main__":
    solution = Solution.from_file(Path(__file__).parent / "input.txt")
    solution.display_description()
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

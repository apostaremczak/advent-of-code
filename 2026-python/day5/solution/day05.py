"""
Advent of Code 2026 - Day 5
"""
from pathlib import Path
from aoc_template import BaseSolution
import re
from itertools import permutations, combinations_with_replacement

def press_buttons(buttons: list[str]):
    display = 0
    for button in buttons:
        if re.match(r"^\d+$", button):
            if display == 0:
                display = int(button)
            else:
                display = int(str(display) + button)
        elif button.startswith("*"):
            factor = int(button[1:])
            display *= factor
        elif button.startswith("/"):
            divider = int(button[1:])
            display //= divider
        elif "->" in button:
            original, replacement = button.split("->")
            new_display = ""
            for char in str(display):
                if char == original:
                    new_display += replacement
                else:
                    new_display += char
            display = int(new_display)
        elif button == "oct":
            display = int(str(oct(display).replace("0o", "")))
        elif button == "bksp":
            if 0 <= display <= 9:
                display = 0
            if display >= 10:
                display = int(str(display)[:-1])
        else:
            raise ValueError(f"Incorrect button value: '{button}'")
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
        # TODO: Implement part 2
        pass


if __name__ == "__main__":
    solution = Solution.from_file(Path(__file__).parent / "input.txt")
    solution.display_description()
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

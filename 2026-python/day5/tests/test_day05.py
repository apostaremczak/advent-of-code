"""Tests for Day 5 solution."""
import pytest
import sys
from pathlib import Path

# Add parent directory to path to import solution
sys.path.insert(0, str(Path(__file__).parent.parent / "solution"))
from day05 import Solution, press_buttons


@pytest.fixture
def example_input():
    """Example input for testing."""
    return """[9] [*9] [/2] [1->9] [oct] [bksp]"""


@pytest.fixture
def solution(example_input):
    """Create solution instance with example input."""
    return Solution(example_input)


def test_parse_input(solution):
    """Test input parsing."""
    # TODO: Add parsing tests
    pass


def test_part1(solution):
    """Test part 1 solution."""
    expected = 4268
    assert solution.part1() == expected


def test_part2(solution):
    """Test part 2 solution."""
    # TODO: Add part 2 tests
    expected = None  # Replace with expected value
    # assert solution.part2() == expected


def test_press_buttons():
    assert press_buttons(["9", "oct", "bksp"]) == 1
    assert press_buttons(["9", "/2", "/2"]) == 2
    assert press_buttons(["9", "*9", "bksp"]) == 8
    assert press_buttons(["9", "*9", "1->9"]) == 89

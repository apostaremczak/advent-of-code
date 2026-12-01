"""Tests for Day 1 solution."""
import pytest
import sys
from pathlib import Path

# Add parent directory to path to import solution
sys.path.insert(0, str(Path(__file__).parent.parent / "solution"))
from day01 import Solution


@pytest.fixture
def example_input():
    """Example input for testing."""
    return """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


@pytest.fixture
def solution(example_input):
    """Create solution instance with example input."""
    return Solution(example_input)


def test_part1(solution):
    """Test part 1 solution."""
    expected = 186276
    assert solution.part1() == expected


def test_part2(solution):
    """Test part 2 solution."""
    expected = 193050
    assert solution.part2() == expected

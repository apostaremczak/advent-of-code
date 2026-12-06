"""Tests for Day 6 solution."""
import pytest
import sys
from pathlib import Path

# Add parent directory to path to import solution
sys.path.insert(0, str(Path(__file__).parent.parent / "solution"))
from day06 import Solution


@pytest.fixture
def example_input():
    """Example input for testing."""
    return """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""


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
    expected = 6
    assert solution.part1() == expected


def test_part2(solution):
    """Test part 2 solution."""
    # TODO: Add part 2 tests
    expected = None  # Replace with expected value
    # assert solution.part2() == expected

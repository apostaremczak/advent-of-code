"""Tests for Day 4 solution."""
import pytest
import sys
from pathlib import Path

# Add parent directory to path to import solution
sys.path.insert(0, str(Path(__file__).parent.parent / "solution"))
from day04 import Solution


@pytest.fixture
def example_input_part_1():
    """Example input for testing."""
    return """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""


@pytest.fixture
def solution_1(example_input_part_1):
    """Create solution instance with example input."""
    return Solution(example_input_part_1)


def test_part1(solution_1):
    """Test part 1 solution."""
    assert Solution("rgbrgbrgbr").part1() == 3
    assert Solution("?rv").part1() == 2
    assert Solution("o??v???y").part1() == 5
    assert Solution("??bg?v??").part1() == 4
    assert Solution("??b?????").part1() == 1
    assert Solution("???").part1() == 1
    assert solution_1.part1() == 16


@pytest.fixture
def example_input_part_2():
    """Example input for testing."""
    return """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""


@pytest.fixture
def solution_2(example_input_part_2):
    """Create solution instance with example input."""
    return Solution(example_input_part_2)


def test_part2(solution_2):
    """Test part 2 solution."""
    assert solution_2.part2() == 16

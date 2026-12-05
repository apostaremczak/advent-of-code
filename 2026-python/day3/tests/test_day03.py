"""Tests for Day 3 solution."""
import pytest
import sys
from pathlib import Path

# Add parent directory to path to import solution
sys.path.insert(0, str(Path(__file__).parent.parent / "solution"))
from day03 import Solution


def test_part1():
    """Test part 1 solution."""
    five_squares = """
#.#.#
.....
#.#.#
.....
#.#.#
"""
    assert Solution(five_squares).part1() == 5

    two_squares = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
    """
    assert Solution(two_squares).part1() == 2

    thirty_squares = """
#####
#####
#####
#####
#####
    """
    assert Solution(thirty_squares).part1() == 30


def test_part2():
    """Test part 2 solution."""
    one_square = """
.#...
....#
.....
#....
...#.
    """
    assert Solution(one_square).part2() == 1

    six_squares = """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""
    assert Solution(six_squares).part2() == 6

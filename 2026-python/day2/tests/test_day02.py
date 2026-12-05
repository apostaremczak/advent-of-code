"""Tests for Day 2 solution."""
import pytest
import sys
from pathlib import Path

# Add parent directory to path to import solution
sys.path.insert(0, str(Path(__file__).parent.parent / "solution"))
from day02 import Solution


def test_part1():
    """Test part 1 solution."""
    assert Solution("obbvb").part1() == 16
    assert Solution("roygbv").part1() == 11
    assert Solution("vbgyor").part1() == 30
    assert Solution("vvvvvv").part1() == 35


def test_part2():
    """Test part 2 solution."""
    assert Solution("vrvbvg").part2() == 33
    assert Solution("groovyyoyo").part2() == 55
    assert Solution("roygbvroygbvroygbv").part2() == 103
    assert Solution("rybryb").part2() == 32

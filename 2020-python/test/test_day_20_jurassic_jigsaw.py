import pytest
from solutions.day_20_jurassic_jigsaw import *

test_input = read_puzzle_input("test/puzzle_inputs/day_20.txt")


def test_find_corner_tiles():
    corner_tiles = set(t.id for t in find_corner_tiles(test_input))
    expected_corners = {1951, 3079, 2971, 1171}
    assert set(corner_tiles) == expected_corners


def test_part_1():
    assert part_1(test_input) == 20899048083289


def test_rotate_tile():
    tile_representation = """
Tile 1:
ABC
DEF
GHI
"""
    tile = Tile(tile_representation.strip())
    tile.rotate_clockwise()
    assert tile.content == ["GDA", "HEB", "IFC"]


def test_part_2():
    assert part_2(test_input) == 273

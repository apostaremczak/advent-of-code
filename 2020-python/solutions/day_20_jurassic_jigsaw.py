import re
import numpy as np
from copy import deepcopy
from itertools import chain
from math import prod, isqrt
from typing import List


class Tile:
    def __init__(self, representation: str):
        tile_lines = representation.split("\n")
        self.id = int(re.findall(r"^Tile (\d+):$", tile_lines[0])[0])
        self.content = tile_lines[1:]
        self.shared_borders = 0

    def get_borders(self):
        top = self.content[0]
        bottom = self.content[-1]
        left = "".join([row[0] for row in self.content])
        right = "".join([row[-1] for row in self.content])
        return [top, right, bottom, left]

    def get_flipped_borders(self):
        return [b[::-1] for b in self.get_borders()]

    def flip(self):
        flipped_content = [row[::-1] for row in self.content]
        self.content = flipped_content

    def rotate_clockwise(self):
        content_array = [list(row) for row in self.content]
        rotated_content = np.rot90(content_array, axes=(1, 0)).tolist()
        self.content = ["".join(row) for row in rotated_content]

    def content_without_borders(self):
        return [row[1:-1] for row in self.content[1:-1]]

    def print(self):
        return "\n".join(self.content)

    def count_monsters(self):
        monster_patterns = [
            re.compile("..................#."),
            re.compile("#....##....##....###"),
            re.compile(".#..#..#..#..#..#..."),
        ]
        concatenated_image = self.content
        monsters_found = 0
        for row in range(len(concatenated_image) - 2):
            for col in range(len(concatenated_image[0]) - 19):
                if all(
                        pattern.match(concatenated_image[row + offset], col)
                        for offset, pattern in enumerate(monster_patterns)
                ):
                    monsters_found += 1
        return monsters_found


def read_puzzle_input(input_file_path: str) -> List[Tile]:
    with open(input_file_path, "r") as f:
        return [Tile(x.strip()) for x in f.read().split("\n\n") if x]


def find_corner_tiles(tiles_: List[Tile]) -> List[Tile]:
    tiles = [deepcopy(t) for t in tiles_]
    all_borders = {
        tile.id: tile.get_borders()
        for tile in tiles
    }

    for tile in tiles:
        other_borders = set(
            chain.from_iterable([
                b for t, b in all_borders.items() if t != tile.id
            ])
        )
        for border in tile.get_borders() + tile.get_flipped_borders():
            if border in other_borders:
                tile.shared_borders += 1
    corner_tiles = [t for t in tiles if t.shared_borders == 2]
    return corner_tiles


def part_1(tiles: List[Tile]) -> int:
    print([t.id for t in find_corner_tiles(tiles)])
    return prod(t.id for t in find_corner_tiles(tiles))


def part_2(tiles_: List[Tile]) -> int:
    tiles = [deepcopy(t) for t in tiles_]

    corner_tiles = find_corner_tiles(tiles)
    # Choose an arbitrary tile to be the top-left corner and build the image from here
    top_left = corner_tiles[0]
    other_borders = {
        border
        for tile in tiles
        if tile.id != top_left.id
        for border in tile.get_borders() + tile.get_flipped_borders()
    }

    # Rotate the initial tile until there's no border at the top and left edge of this tile
    is_top_left_oriented_correctly = False
    rotation_count = 0
    while not is_top_left_oriented_correctly and rotation_count < 4:
        top, right, bottom, left = top_left.get_borders()
        is_top_left_oriented_correctly = top not in other_borders and left not in other_borders
        if not is_top_left_oriented_correctly:
            top_left.rotate_clockwise()
            rotation_count += 1

    assembled_image = [[top_left]]
    used_tile_ids = {top_left.id}
    current_tile = top_left

    # The image is a square; find the side length of that image
    image_side_length = isqrt(len(tiles))

    # Find the left edge of the image: go down until the entire column has been discovered
    while (len(assembled_image)) < image_side_length:
        _, _, required_top_border, _ = current_tile.get_borders()  # The bottom border of the current tile must match the next tile's top border
        for candidate in tiles:
            # Don't consider tiles that have already been used
            if candidate.id in used_tile_ids:
                continue

            # Filter out candidates not matching this tile
            if required_top_border not in candidate.get_borders() + candidate.get_flipped_borders():
                continue

            # We have match; find the candidate's orientation
            is_candidate_oriented_correctly = False
            rotation_count = 0
            while not is_candidate_oriented_correctly and rotation_count < 4:
                top, _, _, _ = candidate.get_borders()
                is_candidate_oriented_correctly = top == required_top_border
                if not is_candidate_oriented_correctly:
                    candidate.rotate_clockwise()
                    rotation_count += 1

            if not is_candidate_oriented_correctly:
                candidate.flip()
                rotation_count = 0

            while not is_candidate_oriented_correctly and rotation_count < 4:
                top, _, _, _ = candidate.get_borders()
                is_candidate_oriented_correctly = top == required_top_border
                if not is_candidate_oriented_correctly:
                    candidate.rotate_clockwise()
                    rotation_count += 1

            # Save a new row with this tile as its first element
            assembled_image.append([candidate])
            used_tile_ids.add(candidate.id)
            current_tile = candidate
            break
        else:
            raise ValueError("Couldn't find the neighbor tile")

    # Go row by row, starting from the left-most image and going to the right
    for row_idx in range(image_side_length):
        # Determine the left-most tile or each row to start with
        current_tile = assembled_image[row_idx][0]

        while len(assembled_image[row_idx]) < image_side_length:
            col_idx = len(assembled_image[row_idx])
            required_left_border = current_tile.get_borders()[1]  # The right border of the current tile must match the next tile's left border
            # if col_idx > 0:
            #     required_top_border = assembled_image[row_idx - 1][col_idx].get_borders()[2]
            #
            for candidate in tiles:
                # Don't consider tiles that have already been used
                if candidate.id in used_tile_ids:
                    continue

                # Filter out candidates not matching this tile
                if required_left_border not in candidate.get_borders() + candidate.get_flipped_borders():
                    continue

                # We have match; find the candidate's orientation
                is_candidate_oriented_correctly = False
                rotation_count = 0
                while not is_candidate_oriented_correctly and rotation_count < 4:
                    top, _, _, left = candidate.get_borders()
                    is_candidate_oriented_correctly = left == required_left_border
                    if not is_candidate_oriented_correctly:
                        candidate.rotate_clockwise()
                        rotation_count += 1

                if not is_candidate_oriented_correctly:
                    candidate.flip()
                    rotation_count = 0
                    while not is_candidate_oriented_correctly and rotation_count < 4:
                        _, _, _, left = candidate.get_borders()
                        is_candidate_oriented_correctly = left == required_left_border
                        if not is_candidate_oriented_correctly:
                            candidate.rotate_clockwise()
                            rotation_count += 1

                assert is_candidate_oriented_correctly, "Failed to find the correct tile orientation"

                # Save to the first row
                assembled_image[row_idx].append(candidate)
                used_tile_ids.add(candidate.id)
                current_tile = candidate
                break
            else:
                raise ValueError("Couldn't find the neighbor tile")

    concatenated_image = []
    for row in assembled_image:
        row_tile_interiors = [tile.content_without_borders() for tile in row]
        row_representation = ["".join(rows) for rows in zip(*row_tile_interiors)]
        concatenated_image.extend(row_representation)

    final_image = "\n".join(concatenated_image)
    image_hash_count = final_image.count("#")

    monster_image = """
                  # 
#    ##    ##    ###
 #  #  #  #  #  #   
    """
    monster_hash_count = monster_image.count("#")

    image_tile = Tile(f"Tile 0:\n{final_image}")

    monsters_found = 0
    rotation_count = 0
    while not monsters_found and rotation_count < 4:
        monsters_found = image_tile.count_monsters()
        if not monsters_found:
            image_tile.rotate_clockwise()
            rotation_count += 1

    if not monsters_found:
        rotation_count = 0
        image_tile.flip()
        while not monsters_found and rotation_count < 4:
            monsters_found = image_tile.count_monsters()
            if not monsters_found:
                image_tile.rotate_clockwise()
                rotation_count += 1
    return image_hash_count - monsters_found * monster_hash_count


if __name__ == '__main__':
    puzzle_input = read_puzzle_input("../puzzle_inputs/day_20.txt")
    print(f"Solution to part 1: {part_1(puzzle_input)}")
    print(f"Solution to part 2: {part_2(puzzle_input)}")

import pathlib


def count_squares(grid: list[str]) -> int:
    count = 0
    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == ".":
                continue
            max_size = min(rows - 1 - r, cols - 1 - c)
            for size in range(1, max_size + 1):
                if (
                    grid[r][c + size] == "#"
                    and grid[r + size][c] == "#"
                    and grid[r + size][c + size] == "#"
                ):
                    count += 1
    return count


def count_rotated_squares(grid: list[str]) -> int:
    trees: set[tuple[int, int]] = set()
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == "#":
                trees.add((r, c))
    count = 0
    for r1, c1 in trees:
        for r2, c2 in trees:
            dr = r2 - r1
            dc = c2 - c1
            if dr < 0 or dc < 1:
                continue
            if (r1 + dc, c1 - dr) in trees and (r1 + dr + dc, c1 + dc - dr) in trees:
                count += 1
    return count


if __name__ == "__main__":
    with open(pathlib.Path(__file__).with_name("input.txt")) as file:
        grid = file.read().split()
    print(count_squares(grid))
    print("---")
    print(count_rotated_squares(grid))

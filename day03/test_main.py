from main import count_rotated_squares, count_squares


def test_1_square():
    grid = [
        "##",
        "##",
    ]
    assert count_squares(grid) == 1


def test_2_squares():
    grid = [
        "#..#",
        ".##.",
        ".##.",
        "#..#",
    ]
    assert count_squares(grid) == 2


def test_5_squares():
    grid = [
        "#.#.#",
        ".....",
        "#.#.#",
        ".....",
        "#.#.#",
    ]
    assert count_squares(grid) == 5


def test_30_squares():
    grid = [
        "#####",
        "#####",
        "#####",
        "#####",
        "#####",
    ]
    assert count_squares(grid) == 30


def test_part2_5_squares():
    grid = [
        "#.###",
        ".##.#",
        "##.##",
        ".#.#.",
        ".##.#",
    ]
    assert count_rotated_squares(grid) == 5


def test_part2_196_squares():
    grid = [
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
    ]
    assert count_rotated_squares(grid) == 196

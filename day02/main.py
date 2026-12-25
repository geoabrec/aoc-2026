def distance(current: int, target: int) -> int:
    total_steps = (target - current) % 6
    if target == current:
        total_steps = 6
    return total_steps


def total_distance(program: str) -> int:
    colors = "roygbv"
    current = 0
    total_steps = 0

    for char in program:
        next_color = colors.index(char)
        total_steps += distance(current, next_color)
        current = next_color

    return total_steps


def rearrange(program: str) -> str:
    arranged_order = "rvbgyo"
    arranged_string = ""

    for color in arranged_order:
        count_in_program = program.count(color)
        arranged_string += color * count_in_program

    return arranged_string


<<<<<<< HEAD
with open("input.txt") as file:
=======
with open("day02/input.txt") as file:
>>>>>>> 5cde223 (feat: solve part 2 of day 02)
    content = file.read().strip()

print(total_distance(rearrange(content)))

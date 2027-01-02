import pathlib

with open(pathlib.Path(__file__).with_name("input.txt")) as f:
    lines = f.read().split()

counts = {}

for line in lines:
    id_num = int(line)
    if id_num in counts:
        counts[id_num] += 1
    else:
        counts[id_num] = 1

ranked = sorted(
    counts.items(), key=lambda pair: pair[1], reverse=False
)  # reverse=True for first challenge

ranked_multiplied = ranked[0][0] * ranked[1][0] * ranked[2][0]

print(ranked_multiplied)

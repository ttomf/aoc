import re

instructions = []

with open("input") as f:
    for line in f.read().splitlines():
        if match := re.match(r"(\w+) is at (-?\d+),(-?\d+)", line):
            instructions.append(
                (
                    match.group(1),
                    "at",
                    int(match.group(2)),
                    int(match.group(3)),
                )
            )
        elif match := re.match(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            instructions.append(
                (
                    match.group(1),
                    "from",
                    int(match.group(2)),
                    int(match.group(3)),
                    match.group(4),
                )
            )
        elif match := re.match(r"(\w+) is between (\w+) and (\w+)", line):
            instructions.append(
                (
                    match.group(1),
                    "between",
                    match.group(2),
                    match.group(3),
                )
            )

pivots = {}

for i in instructions:
    row = {i[0]: 1}
    pos = [0, 0]

    if i[1] == "at":
        pos = i[2:4]
    elif i[1] == "from":
        row[i[4]] = -1
        pos = i[2:4]
    else:
        row[i[0]] = 2
        for name in i[2:]:
            row[name] = row.get(name, 0) - 1

    for name in list(row):
        if name in pivots:
            k = row.pop(name)
            other, p = pivots[name]
            for n, v in other.items():
                row[n] = row.get(n, 0) - k * v
            pos = [pos[j] - k * p[j] for j in range(2)]

    row = {n: v for n, v in row.items() if abs(v) > 1e-10}

    if row:
        name, k = next(iter(row.items()))
        row = {n: v / k for n, v in row.items() if n != name}
        pos = [v / k for v in pos]

        for r, p in pivots.values():
            k = r.pop(name, 0)
            for n, v in row.items():
                r[n] = r.get(n, 0) - k * v
            p[:] = [p[j] - k * pos[j] for j in range(2)]

        pivots[name] = (row, pos)

# part one

print(pivots["SHOVEL"][1])

# part two

print(pivots["X"][1])

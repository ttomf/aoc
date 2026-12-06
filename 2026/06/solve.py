lights = {}

with open("input") as f:
    for line in f.read().splitlines():
        if "-" in line:
            start, ends = line.split("-")
            for end in ends.split(","):
                lights.setdefault(start, []).append(end)
                lights.setdefault(end, []).append(start)

# part one

size = int(len(lights) ** 0.5)
grid = [[""] * size for _ in range(size)]
remaining = list(lights)

for k in remaining:
    if len(lights[k]) == 2:
        grid[0][0] = k
        remaining.remove(k)
        break

for i in range(size):
    for j in range(size):
        if grid[i][j] != "":
            continue

        candidates = lights[grid[i][j - 1]] if j else lights[grid[i - 1][j]]

        for k in remaining:
            if k not in candidates:
                continue
            if (i == 0 or j == 0) and len(lights[k]) != (
                2 if i == size - 1 or j == size - 1 else 3
            ):
                continue
            if i and j and k not in lights[grid[i - 1][j]]:
                continue

            grid[i][j] = k
            remaining.remove(k)
            break

print(grid[size // 2][size // 2])

# part two

target = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
positions = {}

for i, row in enumerate(grid):
    for j, k in enumerate(row):
        if k in target or k == "2026":
            positions[k] = (i, j)

for transform in [
    lambda x, y: (x, y),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (-x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, x),
    lambda x, y: (y, -x),
    lambda x, y: (-y, -x),
]:
    offsets = set()

    for k, (x, y) in target.items():
        i, j = transform(*positions[k])
        offsets.add((x - i, y - j))

    if len(offsets) == 1:
        x, y = transform(*positions["2026"])
        ox, oy = offsets.pop()
        print(f"{x + ox},{y + oy}")
        break

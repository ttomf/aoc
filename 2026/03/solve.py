trees = []

with open("input") as f:
    for y, line in enumerate(f.read().splitlines()):
        for x, char in enumerate(line):
            if char == "#":
                trees.append((x, y))

trees = set(trees)

# part one

squares = 0

for x, left in trees:
    for x2, right in trees:
        if x != x2 or left >= right:
            continue

        if (x + right - left, left) in trees and (x + right - left, right) in trees:
            squares += 1

print(squares)

# part two

squares = 0

for x1, y1 in trees:
    for x2, y2 in trees:
        dx = x2 - x1
        dy = y2 - y1

        if dx < 0 or dy <= 0:
            continue

        if (x1 + dy, y1 - dx) in trees and (x2 + dy, y2 - dx) in trees:
            squares += 1

print(squares)

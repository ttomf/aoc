PATTERN = "roygbv"

with open("input") as f:
    program = f.read()

# part one

pos = 0

for i in program:
    if not i in PATTERN:
        continue
    current = pos % len(PATTERN)
    pos += (PATTERN * 2).index(i, current + 1) - current

print(pos)

# part two

pos = 0

counts = {}

for i in program:
    if not i in PATTERN:
        continue
    if i in counts:
        counts[i] += 1
    else:
        counts[i] = 1

while any(counts.values()):
    current = pos % len(PATTERN)
    slice = (PATTERN * 2)[current + 1 : current + len(PATTERN) + 1]

    for i in range(len(PATTERN)):
        index = len(PATTERN) - i - 1

        if counts.get(slice[index]) and counts[slice[index]] > 0:
            pos += index + 1
            counts[slice[index]] -= 1
            break

print(pos)

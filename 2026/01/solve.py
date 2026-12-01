counts = {}

with open("input") as f:
    for line in f.read().splitlines():
        try:
            id = int(line)
            if id in counts:
                counts[id] += 1
            else:
                counts[id] = 1
        except:
            print("unknown: ", line)

# part one

maxes = sorted(counts.values())[-3:]

prod = 1

for key, value in counts.items():
    if value in maxes:
        prod *= key

print(prod)

# part two

mins = sorted(counts.values())[:3]

prod = 1

for key, value in counts.items():
    if value in mins:
        prod *= key

print(prod)

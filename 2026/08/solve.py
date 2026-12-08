from math import ceil

with open("input") as f:
    lines = f.read().splitlines()
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1])
    length = int(lines[2].split(": ")[1])

# part one

string = seed
n = 1

while len(string) < start + length:
    string += string[n - 1 : n * 2 - 1][::-1]
    n += 1

print(string[start - 1 : start + length - 1])

# part two

start += 100000000000000

string = seed


def get_at(num):
    if 1 <= num <= len(string):
        return string[num - 1]
    else:
        num = num - len(string)
        pivot = ceil((2 * num + 1 / 4) ** 0.5 - 0.5)
        offset = (pivot * (pivot + 1)) // 2 - num
        target = pivot + offset
        return get_at(target)


print("".join(get_at(num) for num in range(start, start + length)))

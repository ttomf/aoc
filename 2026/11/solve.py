instructions = []

with open("input") as f:
    for i in f.read().splitlines():
        instructions.append(i.replace("acc = ", ""))

# part one

acc = 2026

for i in instructions:
    if "if" in i:
        num = int(i.split(" ")[-1])
        cond = i.split(" ")[-2]
        if not ((cond == "<" and acc < num) or (cond == ">" and acc > num)):
            continue
    if "acc +" in i:
        acc += int(i.split(" ")[2])
    if "- acc" in i:
        acc = int(i.split(" ")[0]) - acc

print(acc)

# part two

intervals = [2026, 2027]

for i in instructions[::-1]:
    if "acc +" in i:
        num = int(i.split(" ")[2])
        pre = [b - num for b in intervals]

    if "- acc" in i:
        num = int(i.split(" ")[0])
        pre = [num - b + 1 for b in intervals[::-1]]

    if "if" in i:
        num = int(i.split(" ")[-1])
        cond = i.split(" ")[-2]

        if cond == ">":
            num += 1
            L = intervals
            R = pre
        if cond == "<":
            L = pre
            R = intervals

        L = [b for b in L if b < num]
        R = [b for b in R if b > num]

        intervals = L + ([num] if len(L + R) % 2 else []) + R
    else:
        intervals = pre

result = 0

for i in range(0, len(intervals), 2):
    result += intervals[i + 1] - intervals[i]

print(result)

import re
from math import floor

with open("input") as f:
    inp = f.read().strip().split(" ")


def press(num, button):
    if match := re.match(r"\[(\d+)\]", button):
        if num == "0":
            num = match.group(1)
        else:
            num += match.group(1)
    elif match := re.match(r"\[\*(\d+)\]", button):
        num = str(int(num) * int(match.group(1)))
    elif match := re.match(r"\[\/(\d+)\]", button):
        num = str(floor(int(num) / int(match.group(1))))
    elif match := re.match(r"\[(\d+)->(\d+)\]", button):
        num = num.replace(match.group(1), match.group(2))
    elif button == "[oct]":
        num = oct(int(num))[2:]
    elif button == "[bksp]":
        num = num[:-1]
        if num == "":
            num = "0"

    return num


# part one

numbers = set()

for i in inp:
    for j in inp:
        for k in inp:
            num = "0"
            for button in [i, j, k]:
                num = press(num, button)
            numbers.add(int(num))

print(sum(numbers))

# part two

numbers = set()
parts = {0}

while parts:
    new = set()
    for part in parts:
        for button in inp:
            num = int(press(str(part), button))
            if num <= 9999 and not num in numbers:
                numbers.add(num)
                new.add(num)
    parts = new

print(sum(numbers))

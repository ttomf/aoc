with open("input") as f:
    barcodes = f.read().splitlines()

# part one

instructions = 0

for barcode in barcodes:
    if not barcode:
        continue

    for size in range(1, len(barcode) + 1):
        if all(len(set(barcode[start::size]) - {"?"}) <= 1 for start in range(size)):
            instructions += size
            break

print(instructions)

# part two

instructions = 0

barcode = "".join(barcodes)

for size in range(1, len(barcode) + 1):
    if all(len(set(barcode[start::size]) - {"?"}) <= 1 for start in range(size)):
        instructions += size
        break

print(instructions)

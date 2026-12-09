costs = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

dirs = {
    "|": {(-1, 0), (1, 0)},
    "-": {(0, -1), (0, 1)},
    "F": {(1, 0), (0, 1)},
    "7": {(1, 0), (0, -1)},
    "L": {(-1, 0), (0, 1)},
    "J": {(-1, 0), (0, -1)},
    ".": {(-1, 0), (1, 0), (0, -1), (0, 1)},
    "S": {(-1, 0), (1, 0), (0, -1), (0, 1)},
    "#": set(),
}

tiles = {frozenset(dirs[tile]): tile for tile in costs}

with open("input") as f:
    original = [list(line) for line in f.read().splitlines()]

height = len(original)
width = len(original[0])

# part one

grid = [row.copy() for row in original]
positions = {(r, c) for r in range(height) for c in range(width)}

graph = {
    (r, c): {(r + dr, c + dc) for dr, dc in dirs[tile] if (r + dr, c + dc) in positions}
    for r, row in enumerate(grid)
    for c, tile in enumerate(row)
}

while True:
    previous = {pos: neighbors.copy() for pos, neighbors in graph.items()}

    for pos, neighbors in graph.items():
        if len(neighbors) == 2:
            continue

        graph[pos] = {neighbor for neighbor in neighbors if pos in graph[neighbor]}
        connected = {neighbor for neighbor in graph[pos] if len(graph[neighbor]) == 2}

        if len(connected) == 2:
            graph[pos] = connected

    if previous == graph:
        break

print(
    sum(
        costs[tile] * (1 + r + 1000 * c)
        for (r, c), neighbors in graph.items()
        if (tile := tiles.get(frozenset((nr - r, nc - c) for nr, nc in neighbors)))
        is not None
    )
)

# part two

grid = [row.copy() for row in original]
number_traces = sum(tile != "#" for row in grid for tile in row)

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

while True:
    changed = False

    for r in range(height):
        for c in range(width):
            if grid[r][c] != ".":
                continue

            connections = []

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if not (0 <= nr < height and 0 <= nc < width):
                    connections.append("N")
                    continue

                neighbor = grid[nr][nc]

                if neighbor == "." or neighbor == "S":
                    connections.append("?")
                elif (-dr, -dc) in dirs[neighbor]:
                    connections.append("Y")
                else:
                    connections.append("N")

            for direction_index, (dr, dc) in enumerate(directions):
                if connections[direction_index] != "Y":
                    continue

                targets = {
                    (r + target_dr, c + target_dc): target_index
                    for target_index, (target_dr, target_dc) in enumerate(directions)
                    if target_index != direction_index
                }

                current_r, current_c = r + dr, c + dc
                move_r, move_c = dr, dc
                number_cells = 2
                reached = {}

                while 0 <= current_r < height and 0 <= current_c < width:
                    position = (current_r, current_c)

                    if position in targets:
                        reached[targets[position]] = number_cells

                    tile = grid[current_r][current_c]

                    if tile == ".":
                        break

                    number_cells += 1

                    if tile in "|LJ" and move_r != 1:
                        move_r, move_c = -1, 0
                    elif tile in "|F7" and move_r != -1:
                        move_r, move_c = 1, 0
                    elif tile in "-7J" and move_c != 1:
                        move_r, move_c = 0, -1
                    elif tile in "-FL" and move_c != -1:
                        move_r, move_c = 0, 1
                    else:
                        break

                    current_r += move_r
                    current_c += move_c

                for target_index, count in reached.items():
                    if count < number_traces:
                        connections[target_index] = "N"

            up, down, left, right = connections

            if up + down == "YY" or left + right == "NN":
                grid[r][c] = "|"
            if left + right == "YY" or up + down == "NN":
                grid[r][c] = "-"
            if right + down == "YY" or up + left == "NN":
                grid[r][c] = "F"
            if left + down == "YY" or up + right == "NN":
                grid[r][c] = "7"
            if right + up == "YY" or down + left == "NN":
                grid[r][c] = "L"
            if left + up == "YY" or down + right == "NN":
                grid[r][c] = "J"

            if grid[r][c] != ".":
                changed = True

    if not changed:
        break

print(
    sum(
        costs[tile] * (1 + r + 1000 * c)
        for r, row in enumerate(grid)
        for c, tile in enumerate(row)
        if tile in costs
    )
)

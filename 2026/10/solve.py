with open("input") as f:
    inputs = f.read().strip().split("\n\n")

# part one

total = 1

for maze_input in inputs:
    maze = {
        (x, y): cell
        for x, row in enumerate(maze_input.splitlines())
        for y, cell in enumerate(row)
        if cell != "#"
    }

    starts = [p for p in maze if maze[p] == "S"]
    bots = [p for p in maze if maze[p] == "@"]

    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
    dist = {p: 0 for p in starts}
    queue = starts[:]

    for pos in queue:
        for dx, dy in directions:
            next_pos = (pos[0] + dx, pos[1] + dy)

            if next_pos in maze and next_pos not in dist:
                dist[next_pos] = dist[pos] + 1
                queue.append(next_pos)

    total *= sum(dist[p] for p in bots)

print(total)

# part two

total = 1

for maze_input in inputs:
    maze = {
        (x, y): cell
        for x, row in enumerate(maze_input.splitlines())
        for y, cell in enumerate(row)
        if cell != "#"
    }

    starts = [p for p in maze if maze[p] == "S"]
    bots = tuple(p for p in maze if maze[p] == "@")

    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

    moves = {
        p: [
            (p[0] + dx, p[1] + dy) if (p[0] + dx, p[1] + dy) in maze else p
            for dx, dy in directions
        ]
        for p in maze
    }

    dist = {p: 0 for p in starts}
    queue = starts[:]

    for pos in queue:
        for next_pos in moves[pos]:
            if next_pos not in dist:
                dist[next_pos] = dist[pos] + 1
                queue.append(next_pos)

    time = max(dist[p] for p in bots)
    seen = set()
    queue = [[] for _ in range(1000)]
    queue[time] = [bots]

    while max(dist[p] for p in bots):
        while not queue[time]:
            time += 1

        bots = queue[time].pop()

        if bots in seen:
            continue

        seen.add(bots)

        steps = time - max(dist[p] for p in bots) + 1

        for next_bots in zip(*(moves[p] for p in bots)):
            if next_bots not in seen:
                distance = max(dist[p] for p in next_bots)
                queue[steps + distance].append(next_bots)

    total *= time

print(total)

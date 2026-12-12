rooms = {}

with open("input") as f:
    for room in f.read().strip().split("\n\n\n"):
        parts = room.split("\n\n")
        rooms[parts[0][6]] = [
            {
                (r, c): ch
                for r, line in enumerate(parts[i].splitlines())
                for c, ch in enumerate(line)
            }
            for i in (1, 2)
        ]

dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

N = max(rooms["T"][0])[0] + 1

dists = {}

# part one

for name, (_, mundane) in rooms.items():
    dists[name] = {}

    for d1 in dirs:
        start = (N // 2 * (1 + d1[0]), N // 2 * (1 + d1[1]))
        queue = [start]
        dist = {start: 0}

        while queue:
            r, c = queue.pop(0)

            for dr, dc in dirs:
                pos = (r + dr, c + dc)

                if mundane.get(pos) not in (None, "#") and pos not in dist:
                    dist[pos] = dist[r, c] + 1
                    queue.append(pos)

        for d2 in dirs:
            end = (N // 2 * (1 + d2[0]), N // 2 * (1 + d2[1]))

            if d1 != d2 and end in dist:
                dists[name][d1, d2] = dist[end]

for _ in range(9):
    new_dists = {}

    for name, (recursive, _) in rooms.items():
        graph = {}

        for (r, c), ch in recursive.items():
            if ch in dists:
                for (d1, d2), cost in dists[ch].items():
                    graph.setdefault((r, c, d1), []).append(((r, c, d2), cost))

                for dr, dc in dirs:
                    if (r + dr, c + dc) in recursive:
                        graph.setdefault((r, c, (dr, dc)), []).append(
                            ((r + dr, c + dc, (-dr, -dc)), 1)
                        )

        new_dists[name] = {}

        for d1 in dirs:
            start_rec = (N // 2 * (1 + d1[0]), N // 2 * (1 + d1[1]), d1)
            pq = [start_rec]
            cur_dist = {start_rec: 0}
            done = set()

            while pq:
                pos = min(pq, key=lambda p: cur_dist[p])
                pq.remove(pos)

                if pos in done:
                    continue

                done.add(pos)

                for next_pos, cost in graph.get(pos, []):
                    new_dist = cur_dist[pos] + cost

                    if (
                        next_pos not in cur_dist
                        or new_dist < cur_dist[next_pos]
                    ):
                        cur_dist[next_pos] = new_dist
                        pq.append(next_pos)

            for d2 in dirs:
                end_rec = (N // 2 * (1 + d2[0]), N // 2 * (1 + d2[1]), d2)

                if d1 != d2 and end_rec in cur_dist:
                    new_dists[name][d1, d2] = cur_dist[end_rec]

    dists = new_dists


print(dists["T"][(0, -1), (0, 1)])

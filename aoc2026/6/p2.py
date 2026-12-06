from collections import deque

file = [x.strip() for x in open("input.txt").readlines()]

conn_graph = {}
output = 0
for line in file:
    node, rest = line.split("-")
    node = int(node)
    for x in [int(x) for x in rest.split(",")]:
        if x not in conn_graph:
            conn_graph[x] = set()
        conn_graph[x].add(node)
    if node not in conn_graph:
        conn_graph[node] = set()
    conn_graph[node] = conn_graph[node].union({int(x) for x in rest.split(",")})

corner = -1
next_queue = deque()
for node, to in conn_graph.items():
    if len(to) == 2:
        corner = node
        next_queue = deque([(node, (0, 0))])
        break
seen = {}
used_pts = {}
for node in conn_graph:
    seen[node] = False

side_len = int(len(conn_graph) ** 0.5)
for i in range(side_len):
    for j in range(side_len):
        used_pts[(i, j)] = False

posns = {}
adj_count = {}
while len(next_queue) > 0:
    next = next_queue.popleft()
    if seen[next[0]] or used_pts[next[1]]:
        continue
    posns[next[0]] = next[1]
    used_pts[next[1]] = True
    seen[next[0]] = True

    for x in conn_graph[next[0]]:
        if seen[x]:
            continue
        pts = [
            (next[1][0] - 1, next[1][1]),
            (next[1][0] + 1, next[1][1]),
            (next[1][0], next[1][1] - 1),
            (next[1][0], next[1][1] + 1),
        ]
        for pt in pts:
            if pt[0] < 0 or pt[1] < 0 or pt[0] >= side_len or pt[1] >= side_len:
                continue
            if used_pts.get(pt):
                continue
            if (x, pt) not in adj_count:
                adj_count[(x, pt)] = 0
            adj_count[(x, pt)] += 1
            next_queue.append((x, pt))
    next_queue = deque(sorted(next_queue, key=lambda x: adj_count[x], reverse=True))
# trilateration
to_calc = 2026
dist_a = (posns[to_calc][0] - posns[1][0]) ** 2 + (posns[to_calc][1] - posns[1][1]) ** 2
dist_b = (posns[to_calc][0] - posns[2][0]) ** 2 + (posns[to_calc][1] - posns[2][1]) ** 2
dist_c = (posns[to_calc][0] - posns[3][0]) ** 2 + (posns[to_calc][1] - posns[3][1]) ** 2
# solve for intersection of (x-47)^2 + (y-30)^2, (x-29)^2+(y-59)^2, (x-56)^2+(y-35)^2
# https://math.stackexchange.com/questions/884807/find-x-location-using-3-known-x-y-location-using-trilateration
A = -2 * 47 + 2 * 29
B = -2 * 30 + 2 * 59
C = dist_a - dist_b - (47) ** 2 + (29) ** 2 - (30**2) + (59) ** 2
D = -2 * 29 + 2 * 56
E = -2 * 59 + 2 * 35
F = dist_b - dist_c - (29) ** 2 + (56) ** 2 - (59) ** 2 + (35) ** 2
print((C * E - F * B) / (E * A - B * D), (C * D - A * F) / (B * D - A * E))

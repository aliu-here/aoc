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

side_len = int(len(conn_graph) ** 0.5)  # 'top' edge
grid = []
for j in range(side_len):
    grid.append([0] * side_len)
corner = -1
used = {}
for node, to in conn_graph.items():
    if len(to) == 2:
        corner = node
        grid[0][0] = node
    used[node] = False
used[corner] = True

one_pos, two_pos, three_pos, poi_pos = (0, 0), (0, 0), (0, 0), (0, 0)

for i in range(side_len):
    for j in range(side_len):
        if i == 0 and j == 0:
            continue
        if i == 0:
            for n in conn_graph[grid[i][j - 1]]:
                if len(conn_graph[n]) < 4 and not used[n]:
                    grid[i][j] = n
                    used[n] = True
                    break
        elif j == 0:
            for n in conn_graph[grid[i - 1][j]]:
                if len(conn_graph[n]) < 4 and not used[n]:
                    grid[i][j] = n
                    used[n] = True
                    break
        else:
            n = conn_graph[grid[i - 1][j]].intersection(conn_graph[grid[i][j - 1]])
            n = next(x for x in list(n) if not used[x])
            grid[i][j] = n
            used[n] = True

for i, row in enumerate(grid):
    for j, val in enumerate(row):
        if val == 1:
            one_pos = (i, j)
        if val == 2:
            two_pos = (i, j)
        if val == 3:
            three_pos = (i, j)
        if val == 2026:
            poi_pos = (i, j)
print(grid[side_len // 2][side_len // 2])
# trilateration
to_calc = 2026
dist_a = (poi_pos[0] - one_pos[0]) ** 2 + (poi_pos[1] - one_pos[1]) ** 2
dist_b = (poi_pos[0] - two_pos[0]) ** 2 + (poi_pos[1] - two_pos[1]) ** 2
dist_c = (poi_pos[0] - three_pos[0]) ** 2 + (poi_pos[1] - three_pos[1]) ** 2
# solve for intersection of (x-47)^2 + (y-30)^2, (x-29)^2+(y-59)^2, (x-56)^2+(y-35)^2
# https://math.stackexchange.com/questions/884807/find-x-location-using-3-known-x-y-location-using-trilateration
A = -2 * 47 + 2 * 29
B = -2 * 30 + 2 * 59
C = dist_a - dist_b - (47) ** 2 + (29) ** 2 - (30**2) + (59) ** 2
D = -2 * 29 + 2 * 56
E = -2 * 59 + 2 * 35
F = dist_b - dist_c - (29) ** 2 + (56) ** 2 - (59) ** 2 + (35) ** 2
print((C * E - F * B) / (E * A - B * D), (C * D - A * F) / (B * D - A * E))

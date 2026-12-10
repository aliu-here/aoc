import copy

file = [x.strip() for x in open("input.txt").readlines()]

map = {"l": 0, "u": 1, "r": 2, "d": 3}
rev = {0: "l", 1: "u", 2: "r", 3: "d"}
opps = {"l": "r", "r": "l", "u": "d", "d": "u"}
enum = {"maybe": 0, "yes": 1, "no": 2}

possible_connections = []
for i in range(len(file)):
    tmp = []
    for i in range(len(file[0])):
        tmp.append([enum["maybe"]] * 4)
    possible_connections.append(tmp)
map_chars = {
    "7": [1, 2, 2, 1],
    "F": [2, 2, 1, 1],
    "J": [1, 1, 2, 2],
    "L": [2, 1, 1, 2],
    "|": [2, 1, 2, 1],
    "-": [1, 2, 1, 2],
    "#": [2, 2, 2, 2],
    ".": [0, 0, 0, 0],
}

for i, row in enumerate(file):
    for j, char in enumerate(row):
        possible_connections[i][j] = copy.deepcopy(map_chars[char])

for i in range(len(file[0])):
    possible_connections[0][i][map["u"]] = enum["no"]
    possible_connections[-1][i][map["d"]] = enum["no"]

for i in range(len(file)):
    possible_connections[i][0][map["l"]] = enum["no"]
    possible_connections[i][-1][map["r"]] = enum["no"]


def print_grid(a):
    out = 0
    wrong = []
    for i, row in enumerate(a):
        for j, x in enumerate(row):
            bin_dig = [
                ".",
                "╷",
                "╶",
                "┌",
                "╵",
                "│",
                "└",
                "├",
                "╴",
                "┐",
                "─",
                "┬",
                "┘",
                "┤",
                "┴",
                "┼",
            ]
            print(
                bin_dig[
                    int(
                        "".join(
                            [str(n) for n in [1 if a == enum["yes"] else 0 for a in x]]
                        ),
                        2,
                    )
                ],
                end="",
            )
            if x == [enum["no"]] * 4:
                out += 0
            elif x == [enum["no"], enum["yes"], enum["no"], enum["yes"]]:
                out += 2 * (1 + 1 * i + 1000 * j)
            elif x == [enum["yes"], enum["no"], enum["yes"], enum["no"]]:
                out += 3 * (1 + 1 * i + 1000 * j)
            elif x == [enum["yes"], enum["no"], enum["no"], enum["yes"]]:
                out += 7 * (1 + 1 * i + 1000 * j)
            elif x == [enum["yes"], enum["yes"], enum["no"], enum["no"]]:
                out += 13 * (1 + 1 * i + 1000 * j)
            elif x == [enum["no"], enum["yes"], enum["yes"], enum["no"]]:
                out += 11 * (1 + 1 * i + 1000 * j)
            elif x == [enum["no"], enum["no"], enum["yes"], enum["yes"]]:
                out += 5 * (1 + 1 * i + 1000 * j)
            else:
                wrong.append(((i, j), x))
        print()
    print()
    return out, wrong


def can_match(a, b):
    return sum([a[i] == b[i] or b[i] == 0 or a[i] == 0 for i in range(4)]) == 4


def add_edge(groups, edge, already_seen):
    already_seen.add(edge)
    already_seen.add((edge[1], edge[0]))
    edge = set(edge)
    tmp = []
    for group in groups:
        if not edge.isdisjoint(group):
            edge = edge.union(group)
        else:
            tmp.append(group)
    tmp.append(edge)
    return tmp


def makes_cycle(groups, edge, already_seen):
    edge = set(edge)
    for group in groups:
        if edge in groups:
            return True
    return False


adj = [(0, -1), (-1, 0), (0, +1), (+1, 0)]
prev_grid = []
while possible_connections != prev_grid:
    prev_grid = copy.deepcopy(possible_connections)
    # print_grid(possible_connections)
    for i, row in enumerate(possible_connections):
        for j, val in enumerate(row):
            for idx, x in enumerate(adj):
                new_coord = (i + x[0], j + x[1])
                if (
                    new_coord[0] < 0
                    or new_coord[1] < 0
                    or new_coord[0] >= len(file)
                    or new_coord[1] >= len(file[0])
                    or val[map["lurd"[idx]]] == 0
                ):
                    continue
                possible_connections[new_coord[0]][new_coord[1]][
                    map[opps["lurd"[idx]]]
                ] = val[map["lurd"[idx]]]
    # print_grid(possible_connections)

    for i, row in enumerate(possible_connections):
        for j, val in enumerate(row):
            known_count = sum([1 if x == enum["yes"] else 0 for x in val])
            if known_count == 2:
                for idx, x in enumerate(val):
                    if x != enum["yes"]:
                        val[idx] = enum["no"]
            known_count = sum([1 if x == enum["no"] else 0 for x in val])
            if known_count == 2:
                for idx, x in enumerate(val):
                    if x != enum["no"]:
                        val[idx] = enum["yes"]

# print(print_grid(possible_connections))


def get_edges(possible_connections):
    groups = []
    seen = set()
    for i, row in enumerate(possible_connections):
        for j, col in enumerate(row):
            for x, offset in enumerate(adj):
                next_pos = (i + offset[0], j + offset[1])
                if (
                    next_pos[0] < 0
                    or next_pos[1] < 0
                    or next_pos[0] >= len(file)
                    or next_pos[1] >= len(file[0])
                ):
                    continue
                if col[x] == enum["yes"]:
                    groups = add_edge(groups, ((i, j), next_pos), seen)
    return groups, seen


def group_num(groups, obj):
    if obj in seen:
        return -1
    for i, group in enumerate(groups):
        if obj in group:
            return i
    return -1


def would_make_cycle(groups, obj1, obj2, seen):
    num_1, num_2 = group_num(groups, obj1), group_num(groups, obj2)
    return num_1 == num_2 and num_1 != -1 and (obj1, obj2) not in seen


groups, seen = get_edges(possible_connections)
# print(possible_connections)
# print("\n".join([str(x) for x in groups]))
# print(print_grid(possible_connections))
# print(print_grid(fill_in_backtrack(groups, possible_connections, seen)))
prev_grid = []
det_count = 0
while possible_connections != prev_grid:
    prev_grid = copy.deepcopy(possible_connections)
    # print_grid(possible_connections)
    for i, row in enumerate(possible_connections):
        for j, val in enumerate(row):
            for idx, x in enumerate(adj):
                new_coord = (i + x[0], j + x[1])
                if (
                    new_coord[0] < 0
                    or new_coord[1] < 0
                    or new_coord[0] >= len(file)
                    or new_coord[1] >= len(file[0])
                ):
                    continue
                if (
                    would_make_cycle(groups, (i, j), new_coord, seen)
                    and len(groups) > 1
                ):
                    val[idx] = enum["no"]
                if val[idx] != 0:
                    possible_connections[new_coord[0]][new_coord[1]][
                        map[opps["lurd"[idx]]]
                    ] = val[idx]
            known_count = sum([1 if x == enum["no"] else 0 for x in val])
            if known_count == 2:
                for idx, x in enumerate(val):
                    new_coord = (i + adj[idx][0], j + adj[idx][1])
                    if x == enum["maybe"]:
                        val[idx] = enum["yes"]
                        possible_connections[new_coord[0]][new_coord[1]][
                            map[opps["lurd"[idx]]]
                        ] = enum["yes"]
                        groups = add_edge(groups, ((i, j), new_coord), seen)

            known_count = sum([1 if x == enum["yes"] else 0 for x in val])
            if known_count == 2:
                for idx, x in enumerate(val):
                    new_coord = (i + adj[idx][0], j + adj[idx][1])
                    if x == enum["maybe"]:
                        val[idx] = enum["no"]
                        possible_connections[new_coord[0]][new_coord[1]][
                            map[opps["lurd"[idx]]]
                        ] = enum["no"]

print(len(groups))
print(print_grid(possible_connections))

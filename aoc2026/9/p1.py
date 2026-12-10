import copy

file = [x.strip() for x in open("input.txt").readlines()]

map = {"l": 0, "u": 1, "r": 2, "d": 3}
opps = {"l": "r", "r": "l", "u": "d", "d": "u"}
enum = {"maybe": 0, "yes": 1, "no": 2}

possible_connections = []
for i in range(len(file)):
    tmp = []
    for i in range(len(file[0])):
        tmp.append([enum["maybe"]] * 4)
    possible_connections.append(tmp)

for i in range(len(file[0])):
    possible_connections[0][i][map["u"]] = enum["no"]
    possible_connections[-1][i][map["d"]] = enum["no"]

for i in range(len(file)):
    possible_connections[i][0][map["l"]] = enum["no"]
    possible_connections[i][-1][map["r"]] = enum["no"]

for i, row in enumerate(file):
    for j, char in enumerate(row):
        if char == "7":
            possible_connections[i][j][map["r"]] = enum["no"]
            possible_connections[i][j][map["u"]] = enum["no"]
            possible_connections[i][j][map["l"]] = enum["yes"]
            possible_connections[i][j][map["d"]] = enum["yes"]
        elif char == "F":
            possible_connections[i][j][map["l"]] = enum["no"]
            possible_connections[i][j][map["u"]] = enum["no"]
            possible_connections[i][j][map["r"]] = enum["yes"]
            possible_connections[i][j][map["d"]] = enum["yes"]
        elif char == "J":
            possible_connections[i][j][map["r"]] = enum["no"]
            possible_connections[i][j][map["d"]] = enum["no"]
            possible_connections[i][j][map["l"]] = enum["yes"]
            possible_connections[i][j][map["u"]] = enum["yes"]
        elif char == "L":
            possible_connections[i][j][map["l"]] = enum["no"]
            possible_connections[i][j][map["d"]] = enum["no"]
            possible_connections[i][j][map["r"]] = enum["yes"]
            possible_connections[i][j][map["u"]] = enum["yes"]
        elif char == "|":
            possible_connections[i][j][map["l"]] = enum["no"]
            possible_connections[i][j][map["r"]] = enum["no"]
            possible_connections[i][j][map["u"]] = enum["yes"]
            possible_connections[i][j][map["d"]] = enum["yes"]
        elif char == "-":
            possible_connections[i][j][map["u"]] = enum["no"]
            possible_connections[i][j][map["d"]] = enum["no"]
            possible_connections[i][j][map["l"]] = enum["yes"]
            possible_connections[i][j][map["r"]] = enum["yes"]
        elif char == "#":
            possible_connections[i][j] = [
                enum["no"],
                enum["no"],
                enum["no"],
                enum["no"],
            ]
prev_det_traces = -1
determinable_traces = 0


def print_grid(a):
    out = 0
    for i, row in enumerate(a):
        for j, x in enumerate(row):
            if x == [enum["no"]] * 4:
                print("#", end="")
            elif x == [enum["no"], enum["yes"], enum["no"], enum["yes"]]:
                print("|", end="")
                out += 2 * (1 + 1 * i + 1000 * j)
            elif x == [enum["yes"], enum["no"], enum["yes"], enum["no"]]:
                print("-", end="")
                out += 3 * (1 + 1 * i + 1000 * j)
            elif x == [enum["yes"], enum["no"], enum["no"], enum["yes"]]:
                print("7", end="")
                out += 7 * (1 + 1 * i + 1000 * j)
            elif x == [enum["yes"], enum["yes"], enum["no"], enum["no"]]:
                print("J", end="")
                out += 13 * (1 + 1 * i + 1000 * j)
            elif x == [enum["no"], enum["yes"], enum["yes"], enum["no"]]:
                print("L", end="")
                out += 11 * (1 + 1 * i + 1000 * j)
            elif x == [enum["no"], enum["no"], enum["yes"], enum["yes"]]:
                print("F", end="")
                out += 5 * (1 + 1 * i + 1000 * j)
            else:
                print(".", end="")
        print()
    print()
    return out


prev_grid = []
while possible_connections != prev_grid:
    prev_det_traces = determinable_traces
    prev_grid = copy.deepcopy(possible_connections)
    print_grid(possible_connections)
    adj = [(0, -1), (-1, 0), (0, +1), (+1, 0)]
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
    print_grid(possible_connections)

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
    determinable_traces = 0
    print_grid(possible_connections)
    for i, row in enumerate(possible_connections):
        for j, val in enumerate(row):
            if sum([0 if x == 0 else 1 for x in val]) >= 2:
                determinable_traces += 1

print(print_grid(possible_connections))

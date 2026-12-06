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
while len(conn_graph) > 1:
    orig_lens = {}
    for node, to in conn_graph.items():
        orig_lens[node] = len(to)
    next_conn_graph = {}
    to_remove = []
    for node in conn_graph:
        if orig_lens[node] < 4:
            for node_2, to_2 in conn_graph.items():
                conn_graph[node_2] = {x for x in to_2 if x != node}
            to_remove.append(node)

    for node in conn_graph:
        if node not in to_remove:
            next_conn_graph[node] = conn_graph[node]
    conn_graph = next_conn_graph

print([x for x in conn_graph][0])

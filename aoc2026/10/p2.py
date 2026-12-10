from collections import deque
import heapq

file = [x.strip() for x in open("input.txt").readlines()]

adj = [(0, -1), (-1, 0), (0, 1), (1, 0)]


def bfs(grid, x, y):
    visited = []
    for i in range(len(grid)):
        visited.append([-1] * len(grid[0]))
    queue = deque([((x, y), 0)])
    while len(queue) > 0:
        coord, step = queue.popleft()
        next_x, next_y = coord
        if visited[next_x][next_y] != -1:
            continue
        visited[next_x][next_y] = step
        for dir in adj:
            new_x = next_x + dir[0]
            new_y = next_y + dir[1]
            if (
                new_x < 0
                or new_y < 0
                or new_x >= len(grid)
                or new_y >= len(grid[0])
                or visited[new_x][new_y] != -1
                or grid[new_x][new_y] == "#"
            ):
                continue
            queue.append(((new_x, new_y), step + 1))
    return 0, visited


def astar(grid, xs, ys, dist_grids):
    queue = [(0, (xs, ys), 0)]
    heapq.heapify(queue)
    visited = set()

    while len(queue) > 0:
        _, coords, step = heapq.heappop(queue)
        next_x, next_y = coords
        if (next_x, next_y) in visited:
            continue
        visited.add((next_x, next_y))
        works = True
        for x, y in zip(next_x, next_y):
            works = works and grid[x][y] == "S"
        if works:
            return step
        for dir in adj:
            xs, ys = [], []
            for x, y in zip(next_x, next_y):
                new_x, new_y = x + dir[0], y + dir[1]
                if grid[new_x][new_y] == "#":
                    xs.append(x)
                    ys.append(y)
                else:
                    xs.append(new_x)
                    ys.append(new_y)
            xs, ys = tuple(xs), tuple(ys)
            if (xs, ys) in visited:
                continue
            dist = max([dist_grids[i][xs[i]][ys[i]] for i in range(len(xs))])
            heapq.heappush(queue, ((step + 1 + dist, (xs, ys), step + 1)))
    return -1


def solve(grid):
    xs, ys = [], []
    shelter_x, shelter_y = [], []
    for i, row in enumerate(grid):
        for j, char in enumerate(row):
            if char == "@":
                xs.append(i)
                ys.append(j)
            if char == "S":
                shelter_x.append(i)
                shelter_y.append(j)

    dist_grids = [
        bfs(grid, shelter_x[i], shelter_y[i])[1] for i in range(len(shelter_y))
    ]
    out = astar(grid, tuple(xs), tuple(ys), dist_grids)
    print(out)
    return out


grid_num = 0
grid = []
out = 1
for row in file:
    if row == "":
        out *= solve(grid)
        grid_num += 1
        grid = []
        continue
    grid.append(row)

out *= solve(grid)

print(out)

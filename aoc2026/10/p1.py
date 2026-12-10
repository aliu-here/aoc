from collections import deque

file = [x.strip() for x in open("input.txt").readlines()]

adj = [(0, -1), (-1, 0), (0, 1), (1, 0)]


def bfs(grid, x, y):
    visited = []
    for i in range(len(grid)):
        visited.append([False] * len(grid[0]))
    queue = deque([((x, y), 0)])
    while len(queue) > 0:
        coord, step = queue.popleft()
        next_x, next_y = coord
        if grid[next_x][next_y] == "S":
            return step
        if visited[next_x][next_y]:
            continue
        visited[next_x][next_y] = True
        for dir in adj:
            new_x = next_x + dir[0]
            new_y = next_y + dir[1]
            if (
                new_x < 0
                or new_y < 0
                or new_x >= len(grid)
                or new_y >= len(grid[0])
                or visited[new_x][new_y]
                or grid[new_x][new_y] == "#"
            ):
                continue
            queue.append(((new_x, new_y), step + 1))
    return 0


def solve(grid):
    lens = 0
    for i, row in enumerate(grid):
        for j, char in enumerate(row):
            if char == "@":
                lens += bfs(grid, i, j)

    print(lens)
    return lens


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

print(solve(grid))
out *= solve(grid)

print(out)

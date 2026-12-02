file = "r" + open("input.txt").read().strip()
out = 0

mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
for i in range(1, len(file)):
    diff = mapping[file[i]] - mapping[file[i - 1]]
    if diff <= 0:
        diff = min(6 - diff, 6 + diff)
    out += diff

print(f"p1: {out}")

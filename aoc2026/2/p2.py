file = open("input.txt").read().strip()
counts = {}
for ch in file:
    if ch not in counts:
        counts[ch] = 0
    counts[ch] += 1
file = []
for key in "r" + "oygbv"[::-1]:
    if key not in counts:
        continue
    file += [key] * counts[key]
file = "r" + "".join(file)
out = 0

mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
for i in range(1, len(file)):
    diff = mapping[file[i]] - mapping[file[i - 1]]
    if diff <= 0:
        diff = min(6 - diff, 6 + diff)
    out += diff

print(f"p2: {out}")

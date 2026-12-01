inputs = [int(x) for x in open("input.txt").readlines()]
count = {}
for x in inputs:
    if x not in count:
        count[x] = 0
    count[x] += 1

pairs = []
for key in count:
    pairs.append((count[key], key))

pairs = sorted(pairs, key=lambda x: x[0], reverse=True)
a = [x[1] for x in pairs[:3]]
print(f"p1: {a[0] * a[1] * a[2]}")

b = [x[1] for x in pairs[::-1][:3]]
print(f"p2: {b[0] * b[1] * b[2]}")

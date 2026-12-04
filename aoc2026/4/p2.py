file = open("input.txt").read()
file = ["".join(file.splitlines())]
out = 0
for row in file:
    for poss_len in range(1, len(row) + 1):
        init = [x for x in row[:poss_len]]
        works = True
        for idx in range(len(row)):
            if init[idx % poss_len] == "?":
                init[idx % poss_len] = row[idx]
            if init[idx % poss_len] != row[idx] and row[idx] != "?":
                works = False
                break
        if works:
            out += poss_len
            break

print(out)

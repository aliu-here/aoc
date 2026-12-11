file = [x.strip() for x in open("input.txt").readlines()]


def dedup(in_set):
    x = sorted(in_set, key=lambda a: a[0])
    curr_start, curr_end = x[0][0], x[0][1]
    out = []
    for pair in x:
        if pair[0] - curr_end <= 1:
            curr_end = pair[1]
        else:
            out.append((curr_start, curr_end))
            curr_start = pair[0]
            curr_end = pair[1]

    out.append((curr_start, curr_end))
    return set(out)


locs = {(2026, 2026)}
for line in file[::-1]:
    new_locs = set()

    # parsing
    split = line.split()[2:]
    acc_sgn = ""
    literal = 0
    cond_used = False
    cond_gt = False
    cond_literal = 0
    if split[0].isnumeric() or split[0][1:].isnumeric():
        acc_sgn = "-"
        literal = int(split[0])
    else:
        acc_sgn = "+"
        literal = int(split[2])

    if "if" in split:
        cond_used = True
        cond_gt = split[5] == ">"
        cond_literal = int(split[6])

    # logic
    for loc in locs:
        test = (0, 0)
        if acc_sgn == "-":
            test = (literal - loc[1], literal - loc[0])
        else:
            test = (loc[0] - literal, loc[1] - literal)
        if cond_used:
            if cond_gt:
                if test[0] > cond_literal:
                    new_locs.add(test)
                if test[0] <= cond_literal and test[1] > cond_literal:
                    new_locs.add((cond_literal + 1, test[1]))
                if cond_literal >= loc[0]:
                    new_locs.add((loc[0], min(loc[1], cond_literal)))
            else:
                if test[1] < cond_literal:
                    new_locs.add(test)
                if test[1] >= cond_literal and test[0] < cond_literal:
                    new_locs.add((test[0], cond_literal - 1))
                if cond_literal <= loc[1]:
                    new_locs.add((max(cond_literal, loc[0]), loc[1]))
        else:
            new_locs.add(test)
    locs = dedup(new_locs)
print(sum([x[1] - x[0] + 1 for x in locs]))

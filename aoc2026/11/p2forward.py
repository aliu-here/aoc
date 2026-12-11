file = [x.strip() for x in open("input.txt").readlines()]


def dedup(in_set):
    # print(f"{in_set=}")
    starts = sorted([(x[0][0], x[1]) for x in in_set.items()])
    ends = sorted([(x[0][1] + 1, -x[1]) for x in in_set.items()])
    out = {}
    mixed = sorted(starts + ends, key=lambda x: x[0])  # in place sort
    count = 0
    pts = {}
    for pos, bound in mixed:
        count += bound
        pts[pos] = count
    pts = sorted(pts.items(), key=lambda x: x[0])
    # print(f"{pts=}")
    for i in range(len(pts) - 1):
        out[(pts[i][0], pts[i + 1][0] - 1)] = pts[i][1]
    # print(f"{out=}")
    return out


def add(locs, pair, count):
    if pair not in locs:
        locs[pair] = 0
    locs[pair] += count


def mod(loc, literal, acc_sgn):
    modded = (0, 0)
    if acc_sgn == "-":
        modded = (literal - (loc[1]), literal - loc[0])
    else:
        modded = (loc[0] + literal, loc[1] + literal)
    return modded


locs = {(-float("inf"), float("inf")): 1}
for line in file:
    # print(line)
    new_locs = {}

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
    for loc, count in locs.items():
        if cond_used:
            if cond_gt:
                if loc[0] > cond_literal:
                    add(new_locs, mod(loc, literal, acc_sgn), count)
                elif loc[0] <= cond_literal and loc[1] > cond_literal:
                    add(
                        new_locs,
                        mod((cond_literal + 1, loc[1]), literal, acc_sgn),
                        count,
                    )
                    add(new_locs, (loc[0], cond_literal), count)
                else:
                    add(new_locs, loc, count)
            else:
                if loc[1] < cond_literal:
                    add(new_locs, mod(loc, literal, acc_sgn), count)
                elif loc[1] >= cond_literal and loc[0] < cond_literal:
                    add(
                        new_locs,
                        mod((loc[0], cond_literal - 1), literal, acc_sgn),
                        count,
                    )
                    add(new_locs, (cond_literal, loc[1]), count)
                else:
                    add(new_locs, loc, count)
        else:
            add(new_locs, mod(loc, literal, acc_sgn), count)
    locs = dedup(new_locs)
    # print(f"{locs=}")
for rng, count in locs.items():
    if rng[1] >= 2026 and rng[0] <= 2026:
        print(count)
        break

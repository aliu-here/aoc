file = [x.strip() for x in open("input.txt").readlines()]


def rot_90_cw(vec):
    return (vec[1], -vec[0])


def add_vecs(a, b):
    return (a[0] + b[0], a[1] + b[1])


count = 0

locs = []
for i, row in enumerate(file):
    for j, val in enumerate(row):
        if val == "#":
            locs.append((i, j))

for i, pt_a in enumerate(locs):
    for pt_b in locs[:i]:
        diff_vec = (pt_b[0] - pt_a[0], pt_b[1] - pt_a[1])
        test_cw = rot_90_cw(diff_vec)
        curr_pos = add_vecs(test_cw, pt_b)
        for i in range(2):
            if (
                curr_pos[1] < len(file[0])
                and curr_pos[0] < len(file)
                and curr_pos[0] >= 0
                and curr_pos[1] >= 0
            ):
                if file[curr_pos[0]][curr_pos[1]] != "#":
                    break
            else:
                break
            test_cw = rot_90_cw(test_cw)
            curr_pos = add_vecs(test_cw, curr_pos)
        if curr_pos == pt_a:  # should get back to start
            count += 1
count //= 2
print(count)

file = open("input.txt").readlines()

lines = []
equivalents = {}
aug_mat = []
vars = {}
pt_count = 0

for line in file:
    line = [x.strip() for x in line.split(" ")]
    if line[2] == "at":
        pts = [int(x) for x in line[-1].split(",")]
        lines.append((line[0], 1, pts[0] + pts[1] * 1j))
        if line[0] not in vars:
            vars[line[0]] = pt_count
            pt_count += 1
    if line[3] == "from":
        pts = [int(x) for x in line[2].split(",")]
        lines.append((line[0], 2, line[4], pts[0] + pts[1] * 1j))
        if line[0] not in vars:
            vars[line[0]] = pt_count
            pt_count += 1
        if line[4] not in vars:
            vars[line[4]] = pt_count
            pt_count += 1
    if line[2] == "between":
        lines.append((line[0], 3, line[3], line[5]))
        if line[0] not in vars:
            vars[line[0]] = pt_count
            pt_count += 1
        if line[3] not in vars:
            vars[line[3]] = pt_count
            pt_count += 1
        if line[5] not in vars:
            vars[line[5]] = pt_count
            pt_count += 1

for line in lines:
    tmp_row = [0] * pt_count
    if line[1] == 1:
        tmp_row[vars[line[0]]] = 1
        tmp_row += [line[2]]
    elif line[1] == 2:
        tmp_row[vars[line[0]]] = 1
        tmp_row[vars[line[2]]] = -1
        tmp_row += [line[3]]
    elif line[1] == 3:
        tmp_row[vars[line[0]]] = -2
        tmp_row[vars[line[2]]] = 1
        tmp_row[vars[line[3]]] = 1
        tmp_row += [0]
    aug_mat.append(tmp_row)


def first_nonzero(x):
    for i, n in enumerate(x[:-1]):
        if n != 0:
            return i
    return len(x)


aug_mat = sorted(aug_mat, key=lambda x: first_nonzero(x))
print(len(aug_mat))

print(aug_mat[3])

for row in range(len(aug_mat)):
    i = first_nonzero(aug_mat[row])
    if aug_mat[row][i] == 0.0:  # find pivot
        largest_found, idx = 0, -1
        for test_row in range(row + 1, len(aug_mat)):
            if aug_mat[test_row][i] > largest_found:
                largest_found = abs(aug_mat[test_row][i])
                idx = test_row
        if idx != -1:
            tmp = aug_mat[row]
            aug_mat[row] = aug_mat[idx]
            aug_mat[idx] = tmp
        else:
            continue
    for row_2 in range(row + 1, len(aug_mat)):
        factor = aug_mat[row_2][i] / aug_mat[row][i]
        if factor == 0:
            continue
        for x in range(len(aug_mat[row_2])):
            aug_mat[row_2][x] -= aug_mat[row][x] * factor

for row in range(len(aug_mat) - 1, 0, -1):  # rref
    i = first_nonzero(aug_mat[row])
    if aug_mat[row][i] == 0.0:  # find pivot
        largest_found, idx = 0, -1
        for test_row in range(row - 1, 0, -1):
            if aug_mat[test_row][i] > largest_found:
                largest_found = abs(aug_mat[test_row][i])
                idx = test_row
        if idx != -1:
            tmp = aug_mat[row]
            aug_mat[row] = aug_mat[idx]
            aug_mat[idx] = tmp
        else:
            continue
    for row_2 in range(row - 1, 0, -1):
        factor = aug_mat[row_2][i] / aug_mat[row][i]
        if factor == 0:
            continue
        for x in range(len(aug_mat[row_2])):
            aug_mat[row_2][x] -= aug_mat[row][x] * factor

aug_mat = aug_mat[::-1]
posns = {}
solved_rows = 0
prev_solved_rows = -1
solved = set()
while prev_solved_rows < solved_rows:
    prev_solved_rows = solved_rows
    for row in range(len(aug_mat)):
        if row in solved:
            continue
        nonzero_elems = []
        for i, x in enumerate(aug_mat[row][:-1]):
            if x != 0:
                nonzero_elems.append(i)

        if len(nonzero_elems) - sum([x in posns for x in nonzero_elems]) == 1:
            not_solved = [x in posns for x in nonzero_elems].index(False)
            posns[nonzero_elems[0]] = (
                -sum(
                    [
                        aug_mat[row][x] * posns[x]
                        for x in (
                            nonzero_elems[:not_solved] + nonzero_elems[not_solved + 1 :]
                        )
                    ]
                )
                + aug_mat[row][-1]
            ) / aug_mat[row][nonzero_elems[0]]
            solved_rows += 1
            solved.add(row)

print(posns[vars["X"]])

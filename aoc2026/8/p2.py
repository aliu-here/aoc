import math

file = open("input.txt").readlines()
seed = file[0].split()[-1]
start_idx = int(file[1].split()[-1]) + 100000000000000
passwd_len = int(file[2].split()[-1])

# print(passwd_len)


def recurse_solve(idx):
    # print(idx)
    if idx <= len(seed):
        print("\n\n")
        return seed[idx - 1]
    # (n^2 + n)/2 = len
    # print(idx - len(seed))
    # (-1 +- (1 + 4 * 2 * len)**0.5 / 2
    step_num = math.ceil((-1 + (1 + 8 * (idx - len(seed))) ** 0.5) / 2)
    # print(f"{step_num=}")
    len_prev = int((step_num) * (step_num + 1)) / 2 + len(seed) - step_num
    # print(f"{len_prev=}")
    # print(f"{idx - len_prev=}")
    new_idx = int(2 * (step_num) - ((idx) - len_prev))
    return recurse_solve(new_idx)


print(
    "".join(
        [
            recurse_solve(start_idx)
            for start_idx in range(start_idx, start_idx + passwd_len)
        ]
    )
)

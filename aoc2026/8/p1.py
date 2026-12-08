file = open("input.txt").readlines()
seed = file[0].split()[-1]
start_idx = int(file[1].split()[-1])
passwd_len = int(file[2].split()[-1])

print(seed)
i = 1
while len(seed) < start_idx + passwd_len:
    seed += seed[i - 1 : (i - 1 + i)][::-1]
    i += 1
print(seed[start_idx - 1 : start_idx + passwd_len - 1], i)

import ast

file = [x.strip() for x in open("input.txt").readlines()]

acc = 2026
for line in file:
    line = " ".join(line.split()[2:])
    print(line)
    if "if" in line:
        acc = eval(line + " else acc")
    else:
        acc = eval(line)

print(acc)

file = open("input.txt").readlines()

lines = []
posns = {}
for line in file:
    line = line.split(" ")
    if line[2] == "at":
        pts = [int(x) for x in line[-1].split(",")]
        posns[line[0]] = pts[0] + pts[1] * 1j
    if line[3] == "from":
        pts = [int(x) for x in line[2].split(",")]
        lines.append((line[0], 2, line[4].strip(), pts[0] + pts[1] * 1j))
    if line[2] == "between":
        lines.append((line[0], 3, line[3].strip(), line[5].strip()))
while "SHOVEL" not in posns:
    not_evalable = []
    for line in lines:
        if line[1] == 2:
            if line[2] in posns:
                posns[line[0]] = posns[line[2]] + line[3]
            else:
                not_evalable.append(line)
        if line[1] == 3:
            if line[2] in posns and line[3] in posns:
                posns[line[0]] = (posns[line[2]] + posns[line[3]]) / 2
            else:
                not_evalable.append(line)
    lines = not_evalable
print(len(posns))
print(f"{int(posns['SHOVEL'].real)},{int(posns['SHOVEL'].imag)}")

from collections import deque

file = open("input.txt").read()
operations = file.split()

found_numbers = set()

ops_queue = deque([(x, "0") for x in operations])
while len(ops_queue) > 0:
    op, num = ops_queue.popleft()
    num_copy = [x for x in num]
    if op[0] == "[" and op[2] == "]":
        if num_copy == ["0"]:
            num_copy = [op[1]]
        else:
            num_copy.append(op[1])
    elif len(op) == 4:
        if op[1] == "*":
            num_copy = list(str(int("".join(num_copy)) * int(op[2])))
        elif op[1] == "/":
            num_copy = list(str(int("".join(num_copy)) // int(op[2])))
    elif op == "[oct]":
        num_copy = [x for x in oct(int("".join(num_copy)))[2:]]
    elif op == "[bksp]":
        num_copy.pop()
        if len(num_copy) == 0:
            num_copy = ["0"]
    elif len(op) == 6:
        a, b = op[1], op[4]
        num_copy = [x if x != a else b for x in num_copy]
    if len(num_copy) > 4:
        continue
    if ("".join(num_copy)) not in found_numbers:
        found_numbers.add("".join(num_copy))
        ops_queue += deque([(x, "".join(num_copy)) for x in operations])


print(sum([int(x) for x in found_numbers]))

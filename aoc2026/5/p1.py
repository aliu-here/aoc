file = open("input.txt").read()
operations = file.split()

found_numbers = set()


def apply_ops(op_list, num, to_go):
    if to_go == 0:
        return
    for op in op_list:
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
        if ("".join(num_copy), to_go) not in found_numbers:
            found_numbers.add(("".join(num_copy), to_go))
            apply_ops(op_list, "".join(num_copy), to_go - 1)


apply_ops(operations, "0", 3)
print(sum([int(x[0]) for x in found_numbers]))

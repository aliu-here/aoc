file = [x.strip() for x in open("input.txt").readlines()]

# bruteforce
count = 0
for square_size in range(2, min(len(file), len(file[0]))):
    for corner_col in range(len(file[0]) - square_size + 1):
        for corner_row in range(len(file) - square_size + 1):
            if (
                file[corner_col][corner_row] == "#"
                and file[corner_col + square_size - 1][corner_row] == "#"
                and file[corner_col][corner_row + square_size - 1] == "#"
                and file[corner_col + square_size - 1][corner_row + square_size - 1]
                == "#"
            ):
                count += 1

print(count)

import random

out = open("long.txt", "w")
letters = "roygbv"
for i in range(1_000_000_000):
    rand = random.randint(1, 40)
    if rand <= 11:
        out.write(letters[rand // 2])
    else:
        out.write("?")

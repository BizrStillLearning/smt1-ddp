n = 5
for x in range(1, n + 1):
    print(" " * (n - x), end="")
    for y in range(1, 2 * x):
        if y == 1 or y == 2 * x - 1 or x == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()
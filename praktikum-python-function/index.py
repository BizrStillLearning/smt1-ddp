n = 5
for x in range(1, n+1):
    for y in range(n-x):
        print(" ", end="")
    for y in range(1, 2*x):
        if y == 1 or y == 2*x-1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

for x in range(n-1, 0, -1):
    for y in range(n-x):
        print(" ", end="")
    for y in range(1, 2*x):
        if y == 1 or y == 2*x-1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

n = 4

for x in range(1, n + 1):
    print(" " * (n - x), end="")
    for y in range(1, 2 * x):
        if y == 1 or y == 2 * x - 1 or x == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()

n = 5
for i in range(n):
    print(" " * i, end="")
    for j in range(n - i):
        if i == 0 or j == 0 or j == n - i - 1:
            print("* ", end="")
        else:
            print("  ", end="")   # dua spasi biar rapi
    print()
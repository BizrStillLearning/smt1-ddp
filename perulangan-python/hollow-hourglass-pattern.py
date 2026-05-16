n = 5
print("*" * n)
for i in range(1, n//2 + 1):
    print(" " * i + "*" + " " * (n - 2*i - 2) + ("*" if i != n//2 else ""))

for i in range(n//2 - 1 , 0, -1):
    print(" " * i + "*" + " " * (n - 2*1 - 2) + "*")

print("*" * n)
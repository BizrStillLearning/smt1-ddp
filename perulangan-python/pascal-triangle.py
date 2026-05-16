n = 5
segitiga = []

for i in range(n):
    baris = [1] * (i + 1)

    for j in range(1, i):
        baris[j] = segitiga[i - 1][j - 1] + segitiga[i - 1][j]

    segitiga.append(baris)

for i in range(n):
    print(" " * (n - i), end="")

    for angka in segitiga[i]:
        print(angka, end=" ")
    print()
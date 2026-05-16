def x(a, b, c):
    return a + b + c
print(x(5, 6, 7))

def x(a, b, c):
    return a - b - c
print(x(5, 6, 7))

def x(a, b, c):
    return a * b * c
print(x(5, 6, 7))

def x(a, b, c):
    return a / b / c
print(x(5, 6, 7))

def x(a, b, c):
    return a % b % c
print(x(5, 6, 7))

print("=============== lambda function =========================")

x_penjumlahan = lambda a, b, c: a + b + c
print(x_penjumlahan(5, 6, 7))

x_perkalian = lambda a, b, c: a * b * c
print(x_perkalian(5, 6, 7))

x_pengurangan = lambda a, b, c: a - b - c
print(x_pengurangan(5, 6, 7))

x_pembagian = lambda a, b, c: a / b / c
print(x_pembagian(5, 6, 7))

x_sisa_pembagian = lambda a, b, c: a % b % c
print(x_sisa_pembagian(5, 6, 7))
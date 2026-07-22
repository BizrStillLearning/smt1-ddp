R1 = float(input("Masukkan hambatan R1: "))
R2 = float(input("Masukkan hambatan R2: "))
R3 = float(input("Masukkan hambatan R3: "))

Rp = 1 / ((1 / R1) + (1 / R2) + (1 / R3))

print("Hambatan pengganti:", Rp, "Ohm")
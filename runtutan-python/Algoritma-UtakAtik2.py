A = int(input("Masukkan nilai A : "))
B = int(input("Masukkan nilai B : "))

A = A % 5

if A != 0:
    C = B // A
    Y = A != B
    X = A or A > C

    print("B = ", B)
    print("C = ", C)
    print("X = ", X)

else:
    print("Error: A tidak boleh bernilai 0 setelah operasi mod 5")






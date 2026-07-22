input_bilangan = int(input("Input bilangan pengguna: "))

for input_bilangan in range(1, input_bilangan + 1):
    if input_bilangan % 2 == 0:
        print(f"{input_bilangan} genap")
    else:
        print(f"{input_bilangan} ganjil")

angka1 = int(input('Masukkan angka1: '))
angka2 = int(input('Masukkan angka2: '))

if angka1 > 10 and angka2 < 100:
    if angka1 > angka2:
        print("Angka yang lebih besar adalah:", angka1)
    else:
        print("Angka yang lebih besar adalah:", angka2)
else:
    print("Syarat tidak terpenuhi")

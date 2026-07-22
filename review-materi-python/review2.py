bulan = int(input("Masukkan bulan (angka): "))
hari = int(input("Masukkan hari: "))
tahun = int(input("Masukkan tahun (2 digit): "))

if bulan * hari == tahun:
    print("Tanggal tersebut adalah tanggal ajaib ✨")
else:
    print("Tanggal tersebut bukan tanggal ajaib")

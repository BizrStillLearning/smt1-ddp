jam = int(input("Masukkan jam: "))
menit = int(input("Masukkan menit: "))
detik = int(input("Masukkan detik: "))

totalDetik = (jam * 3600) + (menit * 60) + detik

print("Total waktu dalam detik:", totalDetik)
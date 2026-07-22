yenPerDolar = float(input("Nilai Yen untuk 1 Dolar: "))
rupiahPerDolar = float(input("Nilai Rupiah untuk 1 Dolar: "))
rupiah = float(input("Jumlah Rupiah: "))

yen = (rupiah / rupiahPerDolar) * yenPerDolar

print("Hasil konversi ke Yen:", yen)


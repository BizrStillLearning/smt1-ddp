warna1 = input("Masukkan warna primer pertama (merah/biru/kuning): ").lower()
warna2 = input("Masukkan warna primer kedua (merah/biru/kuning): ").lower()

if warna1 not in ["merah", "biru", "kuning"] or warna2 not in ["merah", "biru", "kuning"]:
    print("Error: Masukkan hanya warna primer (merah, biru, atau kuning).")
elif warna1 == warna2:
    print("Warna yang dihasilkan tetap : ", warna1)
elif (warna1 == "merah" and warna2 == "biru") or (warna1 == "biru" and warna2 == "merah"):
    print("Hasil pencampuran warna adalah: ungu ")
elif (warna1 == "merah" and warna2 == "kuning") or (warna1 == "kuning" and warna2 == "merah"):
    print("Hasil pencampuran warna adalah: jingga ")
elif (warna1 == "biru" and warna2 == "kuning") or (warna1 == "kuning" and warna2 == "biru"):
    print("Hasil pencampuran warna adalah: hijau ")
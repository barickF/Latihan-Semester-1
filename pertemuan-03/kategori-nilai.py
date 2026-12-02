# Nama: Barick Faqiliu      NPM :10126099

garis = "=" * 45

print(garis)
print("     PENENTU KATEGORI NILAI")
print(garis)

nama =input("Nama Praktikan :")
nilai = float(input("Nilai akhir (0-100) :"))

if nilai < 0 or nilai > 100:
    print(garis)
    print("Nilai tidak valid. Masukan angka antara 0 - 100")
    print(garis)

else:
    if nilai >= 85:
        huruf = "A"
        predikat = "Sangat Baik"
        status = "Lulus"
    elif nilai >= 70:
        huruf = "B"
        predikat = "Baik"
        status = "Lulus"
    elif nilai >= 60:
        huruf = "c"
        predikat = "Cukup"
        status = "Lulus"
    elif nilai >= 50:
        huruf = "D"
        predikat = "Kurang"
        status = "Tidak Lulus"
    else:
        huruf = "E"
        predikat = "Sangat Kurang"
        status = "Tidak Lulus"

print(garis)
print(f"Nama        : {nama}")
print(f"Nilai       : {nilai:.2f}")
print(f"Huruf       : {huruf}")
print(f"Predikat    : {predikat}")
print(f"Status      : {status} ") 
print(garis)

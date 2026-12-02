garis = "=" * 45

#KELOMPOK FUNGSI PENGELOLAAN
def validasi_nilai(nilai):
    """Mengembalikan True bila nilai berada di rentang 0 sampai seratus."""
    return nilai >= 0 and nilai <=100

def tentukan_huruf(nilai):
    """Mengembalikan huruf mutu berdasarkan nilai"""
    if nilai >= 85:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 60:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"

def tentukan_predikat(huruf):
    """Mengembalikan predikat berdasarkan huruf mutu."""
    if huruf == "A":
        return "Sangat Baik"
    elif huruf == "B":
        return "Baik"
    elif huruf == "C":
        return "Cukup"
    elif huruf == "D":
        return "Kurang"
    else :
        return "Sangat Kurang"

def cek_lulus(nilai, batas=60):
    """Mengembalikan nilai True bila mencapai batas Kelulusan."""
    return nilai >= batas


def tampilkan_hasil(nama,nilai,huruf,predikat,status):
    """Mencetak laporan hasil penilaian."""
    print(garis)
    print(f" Nama          : {nama}")
    print(f" Nilai         : {nilai:.2f}")
    print(f" Huruf         : {huruf}")
    print(f" Predikat      : {predikat}")
    print(f" Status        : {status}")
    print(garis)

#Program utama
print(garis)
print("     PENENTU KATEGORI NILAI")
print(garis)

nama =input("Nama Praktikan :")
nilai = float(input("Nilai akhir (0-100) :"))

if not validasi_nilai(nilai):
    print(garis)
    print("Nilai tidak valid. Masukan angka antara 0 - 100")
    print(garis)

else:
    huruf = tentukan_huruf(nilai)
    predikat = tentukan_predikat(huruf)
    if cek_lulus(nilai):
        status = "LULUS"
    else: 
        status = "TIDAK LULUS"
    tampilkan_hasil(nama,nilai,huruf,predikat,status)
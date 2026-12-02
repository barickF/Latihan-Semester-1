# Kumpulan fungsi pengolah nilai praktikum
 
def validasi_nilai(nilai):
    """Mengembalikan True bila nilai berada di rentang 0 sampai 100."""
    return nilai >= 0 and nilai <= 100
 
# TODO: salin tentukan_huruf, tentukan_predikat, dan cek_lulus
#       dari kategori_nilai_fungsi.py ke berkas ini
def tentukan_huruf(nilai):
    """Mengembalikan huruf mutu berdasarkan nilai."""
    if nilai >= 85:
        return "A"
    elif nilai >= 70:
        return "B"
    # TODO: lengkapi cabang untuk C (>= 60), D (>= 50), dan E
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
    # TODO: lengkapi predikat untuk B, C, D, dan E
    elif huruf == "B":
        return "Baik"
    elif huruf == "C":
        return "Cukup"
    elif huruf == "D":
        return "Kurang"
    else:
        return "Sangat Kurang"
 
def cek_lulus(nilai, batas=60):
    """Mengembalikan True bila nilai mencapai batas kelulusan."""
    # TODO: lengkapi
    return nilai >= batas
 
def hitung_rata_rata(total, banyak):
    """Mengembalikan rata-rata; mengembalikan 0.0 bila banyak data nol."""
    if banyak == 0:
        return 0.0
    return total / banyak
 
def cetak_garis(panjang=50):
    """Mencetak garis pembatas."""
    print("=" * panjang)
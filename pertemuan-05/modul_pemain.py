# Kumpulan fungsi pengelola data pemain
 
def buat_pemain(nama, skor):
    """Mengembalikan satu data pemain dalam bentuk dictionary."""
    return {"nama": nama, "skor": skor}
 
def tambah_pemain(daftar, nama, skor):
    """Menambahkan pemain ke daftar, lalu mengembalikan daftarnya."""
    daftar.append(buat_pemain(nama, skor))
    return daftar
 
def cari_pemain(daftar, nama):
    """Mengembalikan data pemain bernama tertentu, atau None bila tidak ada."""
    for pemain in daftar:
        if pemain["nama"].lower() == nama.lower():
            return pemain
    return None
 
def ambil_skor(pemain):
    """Mengembalikan skor sebuah pemain; dipakai sebagai kunci pengurutan."""
    return pemain["skor"]
 
def hitung_total_skor(daftar):
    """Menjumlahkan seluruh skor pada daftar."""
    total = 0
    for pemain in daftar:
        total += pemain["skor"]
    return total
 
def hitung_rata_skor(daftar):
    """Mengembalikan rata-rata skor; 0.0 bila daftar kosong."""
    if len(daftar) == 0:
        return 0.0
    return hitung_total_skor(daftar) / len(daftar)
 
def pemain_tertinggi(daftar):
    """Mengembalikan pemain berskor tertinggi, atau None bila daftar kosong."""
    if len(daftar) == 0:
        return None
    return max(daftar, key=ambil_skor)
 
def urutkan_peringkat(daftar):
    """Mengembalikan SALINAN daftar terurut dari skor terbesar."""
    return sorted(daftar, key=ambil_skor, reverse=True)
 
# TODO: lengkapi daftar_nama(daftar) memakai list comprehension
def daftar_nama(daftar):
    return[pemain["nama"] for pemain in daftar]

# TODO: lengkapi skor_unik(daftar) yang mengembalikan set
def skor_unik(daftar):
    return{pemain["skor"] for pemain in daftar}

# TODO: lengkapi pemain_lolos(daftar, batas=75) memakai comprehension bersyarat
def pemain_lolos(daftar, batas=75):
    return[pemain for pemain in daftar if pemain["skor"]>=75]

def cetak_garis(panjang=45):
    """Mencetak garis pembatas."""
    print("=" * panjang)
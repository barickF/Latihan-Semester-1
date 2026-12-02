# Nama  : BARICK FAQILIU     NPM : 10126099
 
from modul_karakter import Karakter
 
def tampilkan_tabel(daftar):
    """Menampilkan seluruh karakter dalam bentuk tabel bernomor."""
    if len(daftar) == 0:
        print("  (belum ada karakter)")
        return
    print(f"  {'No':<4}{'Nama':<12}{'HP':>5}{'Serangan':>10}  Status")
    print("  " + "-" * 42)
    for i, k in enumerate(daftar, start=1):
        if k.masih_hidup():
            status = "hidup"
        else:
            status = "gugur"
        print(f"  {i:<4}{k.nama:<12}{k.hp:>5}{k.serangan:>10}  {status}")
 
def cari_karakter(daftar, nama):
    """Mengembalikan objek karakter bernama tertentu, atau None."""
    # TODO: telusuri daftar, bandingkan k.nama.lower() dengan nama.lower()
    for k in daftar:
        if k.nama.lower() == nama.lower():
            return k
    return None

def duel(a, b):
    """Mengadu dua karakter bergiliran sampai salah satu gugur."""
    ronde = 1
    while a.masih_hidup() and b.masih_hidup():
        print(f"  --- Ronde {ronde} ---")
        print("   ", a.serang(b))
        if not b.masih_hidup():
            break
        print("   ", b.serang(a))
        ronde += 1
    # TODO: tentukan pemenang, tampilkan namanya beserta sisa HP,
    #       lalu kembalikan objek pemenangnya
    if a.masih_hidup():
        pemenang = a
    else:
        pemenang = b
    print(f"Pemenang duel   :{pemenang.nama}")
    print(f"Sisa HP   :{pemenang.hp}")
    return pemenang



# ---------- PROGRAM UTAMA ----------
 
daftar = []
daftar.append(Karakter("Arjuna", 100, 15))
daftar.append(Karakter("Rahwana", 120, 12))
daftar.append(Karakter("Srikandi", 90, 18))
 
print("=== DAFTAR KARAKTER SEBELUM DUEL ===")
tampilkan_tabel(daftar)
print()
 
print("=== DUEL: Arjuna melawan Rahwana ===")
duel(daftar[0], daftar[1])
print()
 
print("=== DAFTAR KARAKTER SESUDAH DUEL ===")
tampilkan_tabel(daftar)
print()
print("Total karakter dibuat:", Karakter.jumlah_karakter)
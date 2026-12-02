def sapa(nama):
    """Menampilkan sapaan untuk nama yang dikirim"""
    print(f"hallo, {nama} Selamat datang di praktikum.")

def luas_persegi(sisi):
    """Mengembalikan luas persegi."""
    return sisi *sisi

#Program Utama
sapa("Rani")
sapa("Bagas")

hasil= luas_persegi(5)
print("Luas persegi sisi 5 :", hasil)
print("Luas persegi sisi 12 :", luas_persegi(12))
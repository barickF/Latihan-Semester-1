class Pemain:
    """Menyimpan data seorang pemain sekaligus cara mengolahnya"""

    BATAS_LOLOS = 75

    def __init__(self, nama, skor):
        self.nama = nama
        self.skor = skor

    def tambah_skor(self, poin):
        """Menambahkan skor pemain lalu mengembalikan skor terbarunya."""
        self.skor = self.skor + poin
        return self.skor

    def lolos(self):
        """Mengembalikan True bila mencapai batas kelolosan"""
        return self.skor >= Pemain.BATAS_LOLOS

    def __str__(self):
        return f"{self.nama} ({self.skor})"

    #program utama
daftar =[Pemain("Rani",88), Pemain("Bagas",72), Pemain("Sinta", 95)]

print("---SELURUH PEMAIN---")
for i, p in enumerate (daftar, start=1):
    print(f"{i} .{p}")

#todo : hitung total skor memakai perulangan, seharusnya 255
total = 0
for p in daftar:
    total += p.skor
print("\nTotal Skor :", total)

#todo : tampilan nama pemain yang lolos menggunakan list comprehension
pemain_lolos = [p.nama for p in daftar if p.lolos()]
print("\nPemain yang lolos :", pemain_lolos)

#todo : tampilkan daftar terurut dari skor tertinggi menggunakan sorterd
def ambil_skor(p):
    return p.skor

urut =  sorted(daftar, key = ambil_skor , reverse= True)
print("Urutan Skor Tertinggi :")
for p in urut:
    print("", p)

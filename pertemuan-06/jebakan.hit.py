class KarakterSalah:
    inventaris = []
    def __init__(self, nama):
        self.nama = nama

class KarakterBenar:
    def __init__(self, nama):
        self.nama = nama
        self.inventaris = []

a = KarakterSalah("A")
b = KarakterSalah("B")
a.inventaris.append("pedang")

c = KarakterBenar("C")
d = KarakterBenar("D")
c.inventaris.append("pedang")

print("Inventaris B(Salah) :", b.inventaris)
print("Inventaris D(Benar) :", d.inventaris)

#TUPLR
titik = (10, 20)
print("Tuple :", titik)
print("Elemen Pertama : ", titik[0])
print("Pannjang :", len(titik))

def min_max(data):
    """mengembalikan nilai terkecil dan terbesar sekaligu."""
    return min(data), max(data)

terkecil, terbesar = min_max([88,72,95])
print("Terkecil :", terkecil)
print("Terbesar :", terbesar)
print("Tipe kembalian :", type(min_max([88, 72, 95])))

#SEt
skor_set={88, 72, 95, 72, 88}
print("Set :", skor_set)
print("Banyak elemen :", len(skor_set))
print("Dari List :", set ([1, 1, 2, 3, 3]))
print("Gabungan :", {1, 2, 3} | {3, 4})
print("Irisan :", {1, 2 ,3} & {2, 3, 4})
print("Selisih :", {1, 2, 3} - {2})
skor = [88, 72, 95, 60, 72]

print("Isi List :", skor)
print("Elemen Pertama :", skor[0])
print("Elemen Ketiga :", skor[2])
print("Elemen Terakhir :", skor[-1])
print("Panjang List :", len(skor))

print("Potongan [1:4] :", skor[1:4])
print("Potongan [:3] :", skor[:3])
print("Potongan [2:] :", skor[2:])
print("Dibalik :", skor[::-1])

#mencoba method
skor.append(80)
print("Setelah append :", skor)

skor.insert(1, 100)
print("Setelah insert :", skor)

skor.remove(72)
print("Setelah remove :", skor)

terakhir = skor.pop()
print("pop mengambil :", terakhir, "| Sisa :", skor)

print("sorted() :", sorted(skor), "| List asli :", skor)
hasil = skor.sort()
print("sort() :", skor, "| yang dikembalikan :", hasil)
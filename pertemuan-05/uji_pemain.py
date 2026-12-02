# uji_pemain.py
import modul_pemain as mp
 
data = []
mp.tambah_pemain(data, "Rani", 88)
mp.tambah_pemain(data, "Bagas", 72)
mp.tambah_pemain(data, "Sinta", 95)
mp.tambah_pemain(data, "Dimas", 72)
 
print("jumlah pemain   :", len(data), "seharusnya 4")
print("total skor      :", mp.hitung_total_skor(data), "seharusnya 327")
print("rata-rata       :", f"{mp.hitung_rata_skor(data):.2f}", "seharusnya 81.75")
print("tertinggi       :", mp.pemain_tertinggi(data)["nama"], "seharusnya Sinta")
print("peringkat       :", mp.daftar_nama(mp.urutkan_peringkat(data)))
print("skor unik       :", mp.skor_unik(data), "seharusnya 3 nilai")
print("lolos 75 ke atas:", mp.daftar_nama(mp.pemain_lolos(data)))
print("cari bagas      :", mp.cari_pemain(data, "bagas"))
print("cari Xyz        :", mp.cari_pemain(data, "Xyz"), "seharusnya None")
print("rata data kosong:", mp.hitung_rata_skor([]), "seharusnya 0.0")
print("tertinggi kosong:", mp.pemain_tertinggi([]), "seharusnya None")

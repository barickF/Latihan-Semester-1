data_pemain = [
    {"nama":"Rani", "skor": 88},
    {"nama":"Bagas", "skor": 72},
    {"nama":"Sinta", "skor": 95},
    {"nama":"Dimas", "skor": 72}
]

print("Banyak Pemain    :", len(data_pemain))
print("Pemain pertama   :", data_pemain[0])
print("Nama pemian ke-1 :", data_pemain[0]["nama"])
print("Pemain pertama   :", data_pemain[2]["skor"])

print("---SELURUH DATA---")
for i, pemain in enumerate(data_pemain, start=1):
    print(f" {i}. {pemain['nama']:8} skor {pemain['skor']}")

#LIST COMPREHENSION
nama_saja = [p["nama"] for p in data_pemain]
print("Daftar nama :", nama_saja)

skor_saja = [p["skor"] for p in data_pemain]
print("Daftar skor :", skor_saja)
print("Skor Unik :", set(skor_saja))

lolos = [p["nama"] for p in data_pemain if p["skor"]>=75]
print("Skor 75 ke atas :", lolos)

lolos2 = []
for p in data_pemain:
    if p["skor"] >= 75:
        lolos2.append(p["nama"])
print("Versi perulangan :", lolos2)

#Jebakan Referensi
a = [1, 2, 3]
b = a
b.append(4)
print("a :", a, "|b :", b)

a2 = [1, 2, 3]
b2 = a2.copy()
b2.append(4)
print("a2 =", a2,"|b2 =", b2)
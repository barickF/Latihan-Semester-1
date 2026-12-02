pemain = {"nama" : "Rani", "skor": 88}
print("Seluruh data :", pemain)
print("Nama :",  pemain["nama"])
print("skor :", pemain["skor"])
print("Banyak kunci :", len(pemain))

pemain["level"] = "mahir"
pemain["skor"] = 92
print("Setelah diubah :", pemain)

print("Ada kunci nama :", "nama" in pemain)
print("Ada kunci skor :", "skor" in pemain)
print("Ada kunci umur :", "umur" in pemain)

print("get umur :", pemain.get("umur"))
print("get umur + cadangan :", pemain.get("umur", 0))

print("Daftar kunci :", list(pemain.keys()))
print("Daftar nilai :", list(pemain.values()))

for kunci, nilai in pemain.items():
    print(f"{kunci:8} = {nilai}")

del pemain["level"]
print("Setelah del :", pemain)
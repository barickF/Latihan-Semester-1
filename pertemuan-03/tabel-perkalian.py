angka = int(input("Tampilkan tabel perkalian untuk anngka :"))
print("=" * 22)

for i in range(1, 11):
    print(f"{angka} X {i:d} = {angka * i:3d}")

print("=" * 22)
angka = 3
total = 0

for i in range(5):
    print(angka, end="  ")
    total += angka
    angka *= 3

print("\nJumlah deret =", total)
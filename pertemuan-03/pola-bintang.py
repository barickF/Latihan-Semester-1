# Nama  :Barick Faqiliu     NPM :10126099
 
n = int(input("Masukkan tinggi pola: "))
 
print("--- POLA 1: PERSEGI ---")
for baris in range(n):
    for kolom in range(n):
        print("*", end="")
    print()
 
print("--- POLA 2: SEGITIGA MENAIK ---")
for baris in range(1, n + 1):
    for kolom in range(baris):
        print("*", end="")
    print()
 
print("--- POLA 3: SEGITIGA MENURUN ---")
# TODO: gunakan range(n, 0, -1) pada perulangan luar
for baris in range(n, 0, -1):
    for kolom in range(baris):
        print("*", end="")
    print()
 
print("--- POLA 4: SEGITIGA RATA KANAN ---")
# TODO: satu perulangan dalam untuk spasi sebanyak (n - baris),
#       lalu satu perulangan dalam untuk bintang sebanyak baris
for baris in range(1, n + 1):
    for kolom in range(n - baris):
        print(" ", end="")
    for kolom in range(baris):
        print("*", end="")
    print()


print("--- POLA 5: PIRAMIDA ---")
# TODO: spasi sebanyak (n - baris), bintang sebanyak (2 * baris - 1)
for baris in range(1, n + 1):
    for kolom in range(n - baris):
        print(" ", end="")
    for kolom in range(2 * baris - 1):
        print("*", end="")
    print()
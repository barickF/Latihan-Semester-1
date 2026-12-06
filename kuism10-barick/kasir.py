total_belanja = 0

for i in range(1, 6):
    harga = int(input(f"Masukkan harga barang ke-{i}: Rp "))
    total_belanja += harga

print("Total belanja seluruhnya = Rp", total_belanja)
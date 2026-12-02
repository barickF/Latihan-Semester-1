def hitung_total(harga, jumlah=1, diskon=0.0):
    """Mengambalikan total bayar setelah diskon."""
    subtotal = harga * jumlah
    return subtotal - (subtotal*diskon)

print(hitung_total(10000))
print(hitung_total(10000,3))
print(hitung_total(10000,3,0.1))
print(hitung_total(jumlah = 2, harga=2))

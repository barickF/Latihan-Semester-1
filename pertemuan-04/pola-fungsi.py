def pola_persegi(n):
    """Mencetak pola Persegi berukuran n kali n."""
    for baris in range(n):
        for kolom in range(n):
            print("*", end="")
        print()

def pola_menaik(n):
    """Mencetak segitiga menaik setinggi n."""
    for baris in range(1, n + 1):
        for kolom in range(baris):
            print("*", end="")
        print()

def pola_menurun(n):
    """Mencetak segitiga menurun setinggi n."""
    for baris in range(n, 0, -1):
        for kolom in range(baris):
            print("*", end="")
        print()

def pola_rata_kanan(n):
    """Mencetak segitiga rata kanan setinggi n."""
    for baris in range(1, n + 1):
        for kolom in range(n - baris):
            print(" ", end="")
        for kolom in range(baris):
            print("*", end="")
        print()

def pola_piramida(n):
    """Mencetak piramida setinggi n."""
    for baris in range(1, n + 1):
        for kolom in range(n - baris):
            print(" ", end="")
        for kolom in range(2 * baris - 1):
            print("*", end="")
        print()

def cetak_judul(teks):
    """Mencetak judul pola."""
    print(f"---{teks}---")

    #program utama
tinggi= int(input("Masukan tinggi pola :"))

cetak_judul("POLA 1: PERSEGI")
pola_persegi(tinggi)

cetak_judul("POLA 2: MENAIK")
pola_menaik(tinggi)

cetak_judul("POLA 3: MENURUN")
pola_menurun(tinggi)

cetak_judul("POLA 4: RATA KANAN")
pola_rata_kanan(tinggi)

cetak_judul("POLA 5: PIRAMIDA")
pola_piramida(tinggi)
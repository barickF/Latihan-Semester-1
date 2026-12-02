# Nama  : BARICK FAQILIU     NPM : 10126099
 
import modul_pemain as mp
 
def tampilkan_tabel(daftar):
    """Menampilkan seluruh pemain dalam bentuk tabel bernomor."""
    if len(daftar) == 0:
        print("  (belum ada data pemain)")
        return
    print(f"  {'No':<4}{'Nama':<15}{'Skor':>6}")
    print("  " + "-" * 25)
    for i, pemain in enumerate(daftar, start=1):
        print(f"  {i:<4}{pemain['nama']:<15}{pemain['skor']:>6}")
 
def menu_tambah(daftar):
    """Meminta data pemain baru lalu menambahkannya ke daftar."""
    nama = input("  Nama pemain : ")
    skor = int(input("  Skor (0-100): "))
    mp.tambah_pemain(daftar, nama, skor)
    print(f"  Pemain {nama} berhasil ditambahkan.")
 
def menu_statistik(daftar):
    """Menampilkan ringkasan statistik seluruh pemain."""
    print(f"  Jumlah pemain : {len(daftar)}")
    print(f"  Total skor    : {mp.hitung_total_skor(daftar)}")
    print(f"  Rata-rata     : {mp.hitung_rata_skor(daftar):.2f}")
    juara = mp.pemain_tertinggi(daftar)
    if juara is not None:
        print(f"  Skor tertinggi: {juara['nama']} ({juara['skor']})")
    # TODO: tampilkan skor unik memakai mp.skor_unik(daftar)
    print(f"Skor unik : {mp.skor_unik(daftar)}")

    #PROGRAM UTAMA
data_pemain = []
pilihan = 0

while pilihan != 6:
    mp.cetak_garis()
    print("     APLIKASI PENGELOlA DATA PEMAIN")
    mp.cetak_garis()
    print("1. Tambahkan Pemain")
    print("2. Tampilkan Semua Pemain")
    print("3. Cari Pemain")
    print("4. Statistik")
    print("5. Papan Peringkat")
    print("6. Keluar")

    pilihan = int(input("Pilihan :"))
    print()

    if pilihan ==1:
        menu_tambah(data_pemain)
    elif pilihan == 2:
        tampilkan_tabel(data_pemain)
    elif pilihan == 3:
        n= input(" nama dicari :")
        hasil = mp. cari_pemain(data_pemain, n)
        if hasil is None:
            print("Pemain tidak ditemukan")
        else:
            print("Nama : {hasil}['nama]")
            print("skor : {hasil}['skor]")
    elif pilihan ==4:
        menu_statistik(data_pemain)
    elif pilihan ==5:
        tampilkan_tabel(mp.urutkan_peringkat(data_pemain)) 
    elif pilihan ==6:
        print("Terima Kasih")
    else:
        print("Pilihan Tidak Ditemukan")
        print()       
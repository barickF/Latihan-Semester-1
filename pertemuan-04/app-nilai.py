# Nama  : BARICK FAQILIU     NPM : 10126099
import modul_nilai
 
def minta_nilai(nama):
    """Meminta nilai berulang sampai masukan sah, lalu mengembalikannya."""
    nilai = -1.0
    while not modul_nilai.validasi_nilai(nilai):
        nilai = float(input(f"  Nilai {nama} (0-100) : "))
        if not modul_nilai.validasi_nilai(nilai):
            print("  Nilai di luar rentang. Ulangi.")
    return nilai
 
def proses_satu_mahasiswa(urutan):
    """Meminta data satu mahasiswa, menampilkan hasilnya,
    lalu mengembalikan nilainya."""
    print(f"--- Data mahasiswa ke-{urutan} ---")
    nama = input("  Nama  : ")
    nilai = minta_nilai(nama)
 
    huruf = modul_nilai.tentukan_huruf(nilai)
    predikat = modul_nilai.tentukan_predikat(huruf)
    # TODO: tentukan status memakai modul_nilai.cek_lulus(nilai)
    status = "LULUS" if modul_nilai.cek_lulus(nilai) else "TIDAK LULUS"

    print(f"  Hasil : {nilai:.2f} | {huruf} | {predikat} | {status}")
    print()
    return nilai
 
# ---------- PROGRAM UTAMA ----------
 
modul_nilai.cetak_garis()
print("       APLIKASI PENGOLAH NILAI MODULAR")
modul_nilai.cetak_garis()
 
jumlah = int(input("Banyak mahasiswa : "))
print()
 
total = 0.0
jumlah_lulus = 0
 
for i in range(1, jumlah + 1):
    nilai = proses_satu_mahasiswa(i)
    total += nilai
    # TODO: tambah jumlah_lulus bila modul_nilai.cek_lulus(nilai) bernilai True
    if modul_nilai.cek_lulus(nilai):
        jumlah_lulus += 1
    
modul_nilai.cetak_garis()
print("REKAPITULASI KELAS")
modul_nilai.cetak_garis()
print(f"  Jumlah peserta  : {jumlah}")
print(f"  Nilai rata-rata : {modul_nilai.hitung_rata_rata(total, jumlah):.2f}")
# TODO: tampilkan jumlah lulus dan jumlah tidak lulus
jumlah_tidak_lulus = jumlah - jumlah_lulus

modul_nilai.cetak_garis()
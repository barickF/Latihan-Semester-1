pesan_global = "saya global"

def coba_scope():
    lokal = "Saya Lokal"
    print("Di dalam fungsi, global terbaca :", pesan_global)
    print("Di dalam fungsi, lokal terbaca :", lokal)
    return lokal #Menyimpan variabel lokal

hasil = coba_scope()
print("hasil return ditampung diluar :", hasil)
print(lokal)
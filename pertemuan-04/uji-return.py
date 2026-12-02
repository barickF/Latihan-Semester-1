def kuadrat_cetak(x):
    print(x * x)

def kuadrat_kembali(x):
    return x * x

print("---Versi Cetak---")
a = kuadrat_cetak(4)
print("Nilai yang tersimpan di a :",a )

print("---Versi Return---")
b = kuadrat_kembali(4)
print("Nilai yang tersimpan di b :",b,)
print("b dapat di hitung lagi :", b + 10)

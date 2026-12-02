# uji_karakter.py
from modul_karakter import Karakter
 
a = Karakter("Uji", 100, 15)
b = Karakter("Lawan", 50, 10)
 
print("nama            :", a.nama, "seharusnya Uji")
print("hp awal         :", a.hp, "seharusnya 100")
print("masih hidup     :", a.masih_hidup(), "seharusnya True")
 
a.terkena_serangan(30)
print("kena 30         :", a.hp, "seharusnya 70")
a.terkena_serangan(500)
print("kena 500        :", a.hp, "seharusnya 0 bukan negatif")
print("masih hidup     :", a.masih_hidup(), "seharusnya False")
 
a.pulihkan(500)
print("pulih 500       :", a.hp, "seharusnya 100 bukan 500")
 
a.serang(b)
print("hp lawan        :", b.hp, "seharusnya 35")
print("hp penyerang    :", a.hp, "seharusnya 100 tidak berubah")
 
print("tampilan objek  :", a, "seharusnya memakai __str__")
print("jumlah objek    :", Karakter.jumlah_karakter, "seharusnya 2")

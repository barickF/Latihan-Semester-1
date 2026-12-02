class Karkter:
    """Cetakan untuk seluruh karakter dalam permainan"""
    jumlah_karakter =  0
    HP_MAKSIMAL = 100

    def __init__(self, nama, hp = 100, serangan = 10):
        self.nama = nama
        self.hp = hp
        self.serangan = serangan
        Karkter.jumlah_karakter +=1

    def masih_hidup(self):
        """Mengembalikan True selama HP masih diatas nol"""
        return self.hp > 0 

    def terkena_serangan(self, damage):
        """Mengurangai HP dan menjaga agar tidak negatif."""
        self.hp = self.hp - damage
        if self.hp < 0:
            self.hp = 0
        return self.hp
    def pulihkan(self, jumlah):
        """Menambah HP tanpa melebihi 100."""
        self.hp = self.hp + jumlah
        if self.hp > Karkter.HP_MAKSIMAL:
            self.hp = Karkter.HP_MAKSIMAL
        return self.hp

    def info(self):
        """Mengembalikan keterangan lengkap karakter sebagai string."""
        if self.masih_hidup():
            status = "Hidup"
        else:
            status ="Gugur"
        return f"{self.nama:10} HP {self.hp:3} serangan {self.serangan:2} ({status})"
    
    def serang(self, lawan):
        """Mengurangi HP lawan sebersar nilai serangan objek ini."""
        lawan.terkena_serangan(self.serangan)
        return f"{self.nama} menyerang {lawan.nama} sebesar {self.serangan}. HP {lawan.nama} kini {lawan.hp}"

    def __str__(self):
        """Menentukan tampilan objek ketika dicetak."""
        return f"Karakter({self.nama}, HP={self.hp})"

#program utama
hero = Karkter("Arjuna", 100, 15)
musuh = Karkter("Rahwana", 120, 12)
biasa = Karkter("Prajurut")

print("nama hero    :", hero.nama)
print("HP hero      :", hero.hp)
print("nama musuh   :", musuh.nama)
print("Hp musuh     :", musuh.hp)
print("Prajurit     :", biasa.nama, biasa.hp, biasa.serangan)
print()

hero.hp = 100
print("Setelah hero.hp diubah :")
print("HP Hero  :", hero.hp)
print("HP musuh :", musuh.hp)
print()

print(hero.info())
hero.terkena_serangan(30)
print("setelah kena 30 :", hero.hp)
hero.pulihkan(10)
print("setelah pulih 10 :", hero.hp)
hero.terkena_serangan(200)
print("setelah kena 200 :", hero.hp)
print("masih hidup      :", hero.masih_hidup())
hero.pulihkan(150)
print("setelah pulih 150 :", hero.hp)
print()

hero.hp = 100
musuh.hp = 120
print(hero.serang(musuh))
print(musuh.serang(hero))

print(hero)
print("Jumlah karakter dibuat :", Karkter.jumlah_karakter)
tambahan = Karkter("Bima", 110, 14)
print("Setelah menambah satu :", Karkter.jumlah_karakter)

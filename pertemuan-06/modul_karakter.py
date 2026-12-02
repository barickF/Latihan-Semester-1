class Karakter:
    """Cetakan untuk seluruh karakter dalam permainan"""
    jumlah_karakter =  0
    HP_MAKSIMAL = 100

    def __init__(self, nama, hp = 100, serangan = 10):
        self.nama = nama
        self.hp = hp
        self.serangan = serangan
        Karakter.jumlah_karakter +=1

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
        if self.hp > Karakter.HP_MAKSIMAL:
            self.hp = Karakter.HP_MAKSIMAL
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
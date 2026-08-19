class Hero: 
    # Constructor: Dijalankan saat Hero baru dibuat 
    def __init__(self, name, hp, attack_power): 
        self.name = name # Nama Hero 
        self.hp = hp # Nyawa (Health Point)
        self.attack_power = attack_power # Kekuatan Serangan 

    # Method untuk menampilkan info hero 
    def info(self): 
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}") 

# -- Main Program -- 
# Membuat Object (Instansiasi) 
hero1 = Hero("Layla", 100, 15) 
hero2 = Hero("Zilong", 120, 20) 

# Mengubah nilai hp hero1
hero1.hp = 500

# Mencetak nilai hp hero1 secara langsung
print(hero1.hp)

# Memanggil Method info()
hero1.info() 
hero2.info()

 
class Hero: 
    # Constructor: Dijalankan saat Hero baru dibuat 
    def __init__(self, name, hp, attack_power): 
        self.name = name          # Nama Hero 
        self.hp = hp              # Nyawa (Health Point)  
        self.attack_power = attack_power  # Kekuatan Serangan 

    # Method untuk menampilkan info hero 
    def info(self): 
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}") 

    # Method menyerang: Objek ini (self) menyerang objek lain (lawan) 
    def serang(self, lawan): 
        print(f"{self.name} menyerang {lawan.name}!") 
        lawan.diserang(self.attack_power) 

    # Method diserang: Menerima damage 
    def diserang(self, damage): 
        self.hp -= damage 
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.hp}") 


# -- Main Program -- 
# Membuat Object (Instansiasi) 
hero1 = Hero("Layla", 100, 15) 
hero2 = Hero("Zilong", 120, 20) 

# Memanggil Method Info
hero1.info() 
hero2.info() 

# Output Pertarungan
print("\n--- Pertarungan Dimulai ---") 
hero1.serang(hero2) # Layla menyerang Zilong 
hero2.serang(hero1) # Zilong membalas

# Class Induk (Parent)
class Hero: 
    # Constructor: Dijalankan saat Hero baru dibuat 
    def __init__(self, name, hp, attack_power): 
        self.name = name                 # Nama Hero 
        self.hp = hp                     # Nyawa (Health Point)  
        self.attack_power = attack_power # Kekuatan Serangan 

    # Method untuk menampilkan info hero 
    def info(self): 
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}") 

    # Method menyerang: Objek ini (self) menyerang objek lain (lawan) 
    def serang(self, lawan): 
        print(f"{self.name} menyerang {lawan.name}!") 
        lawan.diserang(self.attack_power) 

    # Method diserang: Menerima damage 
    def diserang(self, damage): 
        self.hp -= damage 
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.hp}") 


# Class Anak (Child) - Warisan dari Hero
class Mage(Hero): 
    def __init__(self, name, hp, attack_power, mana): 
        # Memanggil constructor milik Parent (Hero) 
        super().__init__(name, hp, attack_power) 
        self.mana = mana 

    # Overriding method info
    def info(self): 
        print(f"{self.name} [Mage] | HP: {self.hp} | Mana: {self.mana}") 
      
    # Mage punya skill khusus 
    def skill_fireball(self, lawan): 
        if self.mana >= 20: 
            print(f"{self.name} menggunakan Fireball ke {lawan.name}!") 
            self.mana -= 20 
            lawan.diserang(self.attack_power * 2) # Damage 2x lipat
        else: 
            print(f"{self.name} gagal skill! Mana tidak cukup.") 


# -- Main Program -- 
print("--- Update Class Hero ---") 
eudora = Mage("Eudora", 80, 30, 100) 
balmond = Hero("Balmond", 200, 10) 

eudora.info() 
print("-----------------------")
eudora.serang(balmond)         # Serangan biasa (warisan dari Hero) 
print("-----------------------")
eudora.skill_fireball(balmond) # Skill khusus Mage

class Hero: 
    def __init__(self, nama, hp_awal): 
        self.nama = nama 
        # Enkapsulasi: HP bersifat Private (menggunakan dua garis bawah __)
        self.__hp = hp_awal 

    # GETTER: Cara resmi melihat HP 
    def get_hp(self): 
        return self.__hp 

    # SETTER: Cara resmi mengubah HP (dengan validasi/aturan) 
    def set_hp(self, nilai_baru): 
        if nilai_baru < 0: 
            self.__hp = 0  # HP tidak boleh negatif 
        elif nilai_baru > 1000: 
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.") 
            self.__hp = 1000 
        else: 
            self.__hp = nilai_baru 

    def diserang(self, damage): 
        # Memanfaatkan getter & setter agar perubahan HP tetap aman dan tervalidasi
        sisa_hp = self.get_hp() - damage 
        self.set_hp(sisa_hp) 
        print(f"{self.nama} terkena damage {damage}. Sisa HP: {self.get_hp()}") 


# -- Uji Coba -- 
hero1 = Hero("Layla", 100) 

# Percobaan 1: Mengubah HP menjadi negatif (-50)
print("--- Percobaan Set HP Negatif ---")
hero1.set_hp(-50) 
print(f"Hasil HP Layla: {hero1.get_hp()}")  # Output: 0 (Dibiarkan minimal 0)

# Percobaan 2: Mencoba Cheat HP (9999)
print("\n--- Percobaan Cheat HP ---")
hero1.set_hp(9999) 
print(f"Hasil HP Layla: {hero1.get_hp()}")  # Output: 1000 (Dicegat oleh Setter)

# Percobaan 3: Menerima Damage
print("\n--- Percobaan Diserang ---")
hero1.diserang(200)                         # Sisa HP jadi 800

print(f"Mencoba akses paksa: {hero1._Hero__hp}")




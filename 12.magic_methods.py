'''
1. Magic Method sering disebut dengan dunder method (double underscore method)
2. contohnya __init__ atau __str__
'''
class Karyawan:
    # 1. __init__ (Inisialisasi)
    # Dipanggil secara otomatis saat objek dibuat: Karyawan("Budi", 5000)
    def __init__(self, nama, gaji):
        self.nama = nama
        self.gaji = gaji

    # 2. __str__ (Representasi String yang mudah dibaca)
    # Dipanggil saat fungsi print() digunakan pada objek
    def __str__(self):
        return f"Karyawan: {self.nama}, Gaji: Rp{self.gaji:,.0f}"

# Membuat objek
karyawan_a = Karyawan("Rina", 7500000)

# Python memanggil karyawan_a.__str__() secara internal
print(karyawan_a)
# Output: Karyawan: Rina, Gaji: Rp7,500,000

'''
'''

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    # Magic Method untuk Operator Penambahan (+)
    # Dipanggil secara internal saat kita melakukan: v1 + v2
    def __add__(self, other):
        # Menambahkan komponen x dan y dari dua objek Vector
        new_x = self.x + other.x
        new_y = self.y + other.y
        # Mengembalikan objek Vector baru sebagai hasilnya
        return Vector(new_x, new_y)

# Membuat objek Vector
v1 = Vector(5, 3)
v2 = Vector(1, 7)

# Menggunakan operator penambahan (+). Python memanggil v1.__add__(v2)
v3 = v1 + v2

print(f"V1: {v1}")
print(f"V2: {v2}")
print(f"Hasil Penambahan (V1 + V2): {v3}")
# Output: Hasil Penambahan (V1 + V2): Vector(6, 10)
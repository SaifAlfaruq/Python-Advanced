'''
1. Generator expression adalah cara hemat memori untuk membuat generator/iterator.
2. Sama seperti konsep dari generator.
3. ia hanya menghasilkan elemen satu persatu hanya ketika diminta saja.
4. Kode generator expression mirip dengan list comprehension.
5. Bedanya, list comprehension menggunakan kurung siku []
6. Sedangkan generator expression menggunakan kurung biasa ()
'''
# List Comprehension (Membangun semua data di memori)
list_kuadrat = [x * x for x in range(1, 6)]
print(f"{type(list_kuadrat)}")
print(f"Hasil List: {list_kuadrat}")

# Generator Expression (Membangun iterator, hemat memori)
# Membuat objek generator, tetapi TIDAK menghitung/menyimpan nilai apa pun.
generator_kuadrat = (x * x for x in range(1, 6))
print(f"\n{type(generator_kuadrat)}")

# Untuk mendapatkan nilainya, kita harus mengulanginya:
print("Hasil Generator (diambil satu per satu):")
for nilai in generator_kuadrat:
    print(nilai)
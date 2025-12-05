'''
Functional Programming
1. FP secara sintaks mirip dengan fungsi biasa.
2. bedanya FP kadang dikaitkan dengan lambda atau list comprehension.
3. kalau tidak ada lambda/list comprehension, sintaksnya mirip.
4. bedanya FP list di di dalamnya tidak dapat diubah. tapi ya sintaksnya mirip
'''

# Fungsi Biasa (Mengubah list asli - Side Effect)
def tambahkan_elemen_biasa(data, item):
    data.append(item)
angka = [1, 2]
tambahkan_elemen_biasa(angka, 3)
print(angka) # Output: [1, 2, 3] (List 'angka' berubah)

# Fungsi FP (Mengembalikan list baru - Immutability)
def tambahkan_elemen_fp(data, item):
    return data + [item] # Membuat list baru
angka = [1, 2]
angka_baru = tambahkan_elemen_fp(angka, 3)
print(angka)       # Output: [1, 2] (List 'angka' TIDAK berubah)
print(angka_baru)  # Output: [1, 2, 3]


# fungsi biasa
def kali_dua(x): return x * 2
# fungsi lambda (FP)
kali_dua = lambda x: x * 2

# fungsi biasa
hasil = []
for angka in [1, 2, 3]: hasil.append(angka * 2)
# fungsi list comprehension (FP)
hasil = [angka * 2 for angka in [1, 2, 3]]
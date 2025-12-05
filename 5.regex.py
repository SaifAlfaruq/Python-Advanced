'''
1. Regex adalah karakter khusus. Ada 3 kategori :
- metakarakter, seperti . \d \w \s ^ $
- kuantifier, seperti * + ? {n} {n,} {n,m}
- set karakter, seperti [ ] [a-z] [^ ] ( ) '  '
'''

import re

teks = "Saya sedang belajar Python untuk analisis data."
pola = r"Python" # Menggunakan r'' (raw string) adalah praktik terbaik untuk pola regex

# re.search() mengembalikan objek Match jika ditemukan
hasil_pencarian = re.search(pola, teks)

if hasil_pencarian:
    print(f"Pola ditemukan di posisi: {hasil_pencarian.span()}")
    print(f"Kata yang cocok: {hasil_pencarian.group()}")
else:
    print("Pola tidak ditemukan.")

##
##

teks = "Kode produk adalah P101, stok 50, harga 299000."
pola_angka = r"\d+" 

# re.findall() mengembalikan list semua kecocokan
semua_angka = re.findall(pola_angka, teks)

print(semua_angka)

##
##

teks_asli = "Ini adalah teks dengan banyak spasi."
pola_spasi = r"\s+" 
string_pengganti = "_"

# re.sub(pola, pengganti, teks)
teks_baru = re.sub(pola_spasi, string_pengganti, teks_asli)

print(f"Teks Asli: {teks_asli}")
print(f"Teks Baru: {teks_baru}")
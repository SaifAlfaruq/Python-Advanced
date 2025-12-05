'''
1. iterator adalah mengeluarkan output yang ada di list, tuple, set, string, atau dict.
2. jika datanya banyak, iterator akan mengeluarkannya berurutan satu persatu.
'''

# 1. Objek Iterable (List buah)
buah = ["apel", "pisang", "mangga"]

# 2. Membuat objek Iterator dari Iterable menggunakan iter()
#    (Ini memanggil metode __iter__ di balik layar)
iterator_buah = iter(buah)

# 3. Mengambil elemen berikutnya menggunakan next()
#    (Ini memanggil metode __next__ di balik layar)
print(next(iterator_buah)) 
# Output: apel

print(next(iterator_buah))
# Output: pisang

print(next(iterator_buah))
# Output: mangga

# 4. Saat kita panggil next() lagi, 
#    semua elemen sudah habis, dan akan memunculkan error StopIteration
# print(next(iterator_buah)) 
# Output: StopIteration
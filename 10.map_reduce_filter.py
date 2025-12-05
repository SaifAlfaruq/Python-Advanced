'''
1. map(), reduce(), filter() adalah cara memproses koleksi data tanpa loop for.
2. membuat kode python jadi lebih ringkas
3. list comprehension adalah cara yang lebih pythonic dan simpel ketimbang menggunakan \
    map, filter, dan reduce
4. jadi daripada ribet pakai map, lebih baik pakai list comprehension saja.
'''

'''map/pemetaan'''
# List awal
angka = [1, 2, 3, 4]

# Fungsi yang akan diterapkan ke setiap item
def kali_dua(n):
    return n * 2

# Menggunakan map()
hasil_map = map(kali_dua, angka)

# Karena map mengembalikan iterator, kita konversi ke list untuk melihat hasilnya
print(list(hasil_map))

'''map sering dipake di lambda juga'''
angka = [1, 2, 3, 4]
hasil_lambda = list(map(lambda n: n * 2, angka))

print(hasil_lambda)

##
##

'''filter/penyaringan'''
# List awal
angka = [10, 5, 22, 11, 8]

# Fungsi yang mengembalikan True jika angka genap
def adalah_genap(n):
    return n % 2 == 0

# Menggunakan filter()
hasil_filter = filter(adalah_genap, angka)

print(list(hasil_filter))

'''menggunakan lambda'''
angka = [10, 5, 22, 11, 8]
hasil_lambda = list(filter(lambda n: n % 2 == 0, angka))

print(hasil_lambda)

##
##

'''reduce/reduksi'''
from functools import reduce

# List awal
angka = [1, 2, 3, 4]

# Fungsi yang akan digunakan untuk mengurangi (menjumlahkan dua nilai)
def jumlahkan_akumulatif(x, y):
    # x adalah hasil akumulasi dari operasi sebelumnya
    # y adalah elemen saat ini
    return x + y

# Menggunakan reduce()
hasil_reduce = reduce(jumlahkan_akumulatif, angka)

print(hasil_reduce)
# Output: 10 (1+2 -> 3, 3+3 -> 6, 6+4 -> 10)

'''menggunakan lambda'''
angka = [1, 2, 3, 4]
hasil_lambda = reduce(lambda x, y: x + y, angka)

print(hasil_lambda)
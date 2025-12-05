'''
1. Lambda adalah cara simpel menulis fungsi hanya dengan 1 baris.
2. lambda adalah anonim function
3. Lambda hanya bisa menghasilkan 1 ekspresi.
4. Lambda sangat cocok untuk fungsi kecil yang menggunakan map() filter() atau sorted()
'''

'''
analogi lambda function :
1. function biasa ibarat toko besar yang berisi banyak macam,
2. seperti papan nama, pintu, area penyimpanan, dll.
3. sedangkan lambda function adalah seperti stan dadakan yang menjual hanya 1 jenis produk.
4. lambda hanya perlu papan nama saja.
'''

keranjang_buah = [
    {'nama': 'Apel', 'berat': 150},
    {'nama': 'Pisang', 'berat': 120},
    {'nama': 'Mangga', 'berat': 200},
    {'nama': 'Anggur', 'berat': 50}
]

# function biasa
def ambil_berat(buah):
    return buah['berat']
sorted_biasa = sorted(keranjang_buah, key=ambil_berat)

print(sorted_biasa)

# lambda function
lambda_ambil_berat = lambda buah: buah['berat']
sorted_lambda = sorted(keranjang_buah, key=lambda buah: buah['berat'])

print(sorted_lambda)
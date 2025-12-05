'''
1. Closure adalah "fungsi dalam" yang dilingkup oleh "fungsi luar".
2. Fungsi luar itu seperti variabel yang akan diakses oleh fungsi dalam.
3. Closure membuat free variabel terkunci di dalam.
4. Variable luar bisa saja diganti, itu ribet kalo kita punya banyak fungsi di project kita.
5. solusinya closure, yaitu mengunci variabel untuk beberapa fungsi yang beda sedikit dari variabel konstan (pabrik).
'''
def buat_pengganda(faktor):    
    def pengganda(angka):
        return angka * faktor
    return pengganda 

kali_5 = buat_pengganda(5)
kali_10 = buat_pengganda(10)

print(f"Mengalikan 6 dengan faktor 5: {kali_5(6)}")  # Output: 30
print(f"Mengalikan 6 dengan faktor 10: {kali_10(6)}") # Output: 60

# Bukti: Meskipun buat_pengganda(5) telah selesai, 
# 'kali_5' masih ingat bahwa 'faktor' harus 5.
print(f"Nama variabel bebas yang ditutup: {kali_5.__closure__[0].cell_contents}")
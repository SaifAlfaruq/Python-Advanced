'''
1. Decorator mirip dengan closure.
2. Bedanya closure itu "fokusnya" mempertahankan data variabel fungsi luar.
3. Sedangkan decorator "fokusnya" menambah fungsionalitas di dalam fungsi.
4. Decorator ditandai dengan sintaks @ untuk memanggilnya.
'''

def donat():
    return "Donat polos"

def lapisan_gula(donat_polos):
    
    # Fungsi pembungkus (wrapper)
    def donat_istimewa():
        # Tambahkan fungsionalitas baru (topping)
        topping = "Lapisan gula"
        
        # Panggil fungsi asli (donat polos)
        hasil_donat = donat_polos()
        
        # Gabungkan fungsionalitas
        return hasil_donat + " dengan " + topping
    
    return donat_istimewa

@lapisan_gula  # --> Otomatis mengubah fungsi donat
def donat():
    return "Donat polos"

# Memanggil fungsi 'donat()' sekarang menghasilkan donat yang sudah dihias
hasil = donat() 
print(hasil) 
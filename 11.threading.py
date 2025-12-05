'''
1. Threading adalah cara program berjalan bersamaan.
2. seperti mengunduh, membaca dan menulis, berinteraksi dengan database.
3. Namun python ada batasan GIL (Global Interpreter Lock) dalam threading.
4. Untuk tugas CPU bound, threading bisa menyebabkan overhead.
5. tapi untuk tugas I/O bound, threading tidak masalah.
6. untuk tugas berat CPU bound, gunakan multiprocessing.
7. untuk memproses data array numerik, lebih baik menggunakan numpy daripada multiprocessing.
'''

import threading
import time

def tugas_pertama(nama, durasi):
    """Fungsi yang mensimulasikan tugas yang menunggu (I/O)"""
    print(f"[{nama}]: Memulai tugas. Akan tidur selama {durasi} detik.")
    time.sleep(durasi) # Thread melepaskan GIL dan menunggu
    print(f"[{nama}]: Tugas selesai.")

# --- Bagian Utama Program ---

print("Program utama dimulai.")

# 1. Membuat Thread
# Kita buat dua thread, masing-masing menjalankan tugas_pertama() dengan argumen berbeda.
t1 = threading.Thread(target=tugas_pertama, args=("Thread 1", 4))
t2 = threading.Thread(target=tugas_pertama, args=("Thread 2", 2))

# 2. Memulai Thread
# Ini akan menjalankan tugas secara bersamaan (overlapping)
t1.start()
t2.start()

# 3. Menunggu Thread Selesai (Joining)
# Baris ini memastikan program utama menunggu sampai t1 dan t2 selesai sebelum melanjutkan.
t1.join()
t2.join()

print("Program utama selesai. Semua thread telah bergabung.")
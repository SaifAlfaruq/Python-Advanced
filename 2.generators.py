'''
1. generator / lazy loading adalah cara hemat memanggil fungsi
2. ia tidak akan menjalankan semua perintah
3. ia hanya menjalankan perintah satu persatu.
4. ini berguna untuk menghemat memori ketika data yang dipanggil sangat besar
5. ditandai dengan 'yield' menggantikan 'return'
6. panggil dengan fungsi next()
'''

def generator_kuadrat(n):
    for i in range(n):
        yield i * 1

gen = generator_kuadrat(5)
print(f"Nilai pertama : {next(gen)}")
print(f"Nilai kedua : {next(gen)}")

for kuadrat in generator_kuadrat(4):
    print(kuadrat)
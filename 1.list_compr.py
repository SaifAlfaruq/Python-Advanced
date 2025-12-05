# list comprehension
# adalah cara ringkas dan efisien membuat list di python
kuadrat = [x**2 for x in range(5)]
print(kuadrat)
# di bawah ini adalah list biasa
kuadrat_tradisional = []
for x in range(5):
    kuadrat_tradisional.append(x**2)
print(kuadrat_tradisional)

# contoh list comprehension menggunakan if
kuadrat_genap = [x**2 for x in range(10) if x % 2 == 0]
print(kuadrat_genap)
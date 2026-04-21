angka=int(input("Masukan Angka: "))

for i in range(1, 101):
    if i % 3 == 0:
        angka += 1

print("Jumlah kelipatan 3:", angka)
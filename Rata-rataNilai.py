total = 0

for i in range(5):
    nilai = float(input(f"Masukkan nilai ke-{i+1}: "))
    total += nilai

rata_rata = total / 5
print("Rata-rata:", rata_rata)
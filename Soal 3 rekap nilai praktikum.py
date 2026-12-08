# NIM  : 22615089
# Nama : Mazlan
# MID Algoritma dan Pemrograman - Soal 3: Rekap Nilai Praktikum

# Masukan: tiga mahasiswa, masing-masing nama, nilai tugas, dan nilai kuis
nama1 = input("Nama mahasiswa 1 : ")
tugas1 = float(input("Nilai tugas 1    : "))
kuis1 = float(input("Nilai kuis 1     : "))
nama2 = input("Nama mahasiswa 2 : ")
tugas2 = float(input("Nilai tugas 2    : "))
kuis2 = float(input("Nilai kuis 2     : "))
nama3 = input("Nama mahasiswa 3 : ")
tugas3 = float(input("Nilai tugas 3    : "))
kuis3 = float(input("Nilai kuis 3     : "))

# List berisi tiga tuple (nama, tugas, kuis)
data = [(nama1, tugas1, kuis1), (nama2, tugas2, kuis2), (nama3, tugas3, kuis3)]
total = 0

print()
print(f"{'Nama':<10}{'Tugas':>10}{'Kuis':>10}{'Akhir':>10}")
print("-" * 40)

# Satu loop memproses ketiga tuple sekaligus
for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir
    print(f"{nama:<10}{tugas:>10.2f}{kuis:>10.2f}{akhir:>10.2f}")

# Setelah loop selesai: hitung dan tampilkan rata-rata kelas
rata = total / len(data)
print("-" * 40)
print(f"{'Rata-rata nilai akhir kelas':<30}{rata:>10.2f}")

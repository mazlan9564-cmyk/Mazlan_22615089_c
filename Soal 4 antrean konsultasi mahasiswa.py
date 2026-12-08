# NIM  : 22615089
# Nama : Mazlan
# MID Algoritma dan Pemrograman - Soal 4: Antrean Konsultasi Mahasiswa

nama1 = input("Antrean ke-1    : ")
nama2 = input("Antrean ke-2    : ")
nama3 = input("Antrean ke-3    : ")
nama_baru = input("Nama baru       : ")
nama_prioritas = input("Nama prioritas  : ")

antrean = [nama1, nama2, nama3]

antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)
dilayani = antrean.pop(0)

print()
print("Dilayani        :", dilayani)
print("Sisa antrean    :", antrean)
print("Jumlah tersisa  :", len(antrean))
print("Dua terdepan    :", antrean[:2])
# NIM  : 22615089
# Nama : Mazlan
# MID Algoritma dan Pemrograman - Soal 5: Arsip Peserta Praktikum

nama1 = input("Peserta awal ke-1 : ")
nama2 = input("Peserta awal ke-2 : ")
nama3 = input("Peserta awal ke-3 : ")
peserta_baru = input("Peserta baru      : ")

peserta_awal = [nama1, nama2, nama3]

teks_awal = "\n".join(peserta_awal) + "\n"

with open("peserta_praktikum.txt", "w", encoding="utf-8") as f:
    f.write(teks_awal)

with open("peserta_praktikum.txt", "a", encoding="utf-8") as f:
    f.write(peserta_baru + "\n")

with open("peserta_praktikum.txt", "r", encoding="utf-8") as f:
    isi = f.read()

print()
print("Isi peserta_praktikum.txt:")
print(isi, end="")
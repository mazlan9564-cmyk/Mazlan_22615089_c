# NIM  : 22615089
# Nama : Mazlan
# MID Algoritma dan Pemrograman - Soal 2: Nota Pembelian Paket Praktikum

nama_paket = input("Masukkan nama paket : ")
harga = float(input("Masukkan harga      : "))
jumlah = int(input("Masukkan jumlah     : "))

produk = (nama_paket, harga)

subtotal = produk[1] * jumlah

if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

bayar = subtotal - diskon

print()
print("===== NOTA PEMBELIAN =====")
print(f"{'Paket':<10}: {produk[0]:<15}")
print(f"{'Jumlah':<10}: {jumlah:>15}")
print(f"{'Harga':<10}: Rp {produk[1]:>12.2f}")
print(f"{'Subtotal':<10}: Rp {subtotal:>12.2f}")
print(f"{'Diskon':<10}: Rp {diskon:>12.2f}")
print(f"{'Bayar':<10}: Rp {bayar:>12.2f}")
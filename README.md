# Laporan Penjelasan Codingan - MID Algoritma dan Pemrograman

| | |
|---|---|
| **Nama** | Mazlan |
| **NIM** | 22615089 |
| **Program Studi** | Sistem dan Teknologi Informasi |
| **Universitas** | Universitas Muhammadiyah Kendari |
| **Dosen Pengampu** | Zulqifli Hedrianto Tahir, ST., MT. |
| **Bahasa** | Python 3 |

**Isi repositori:** `Soal_1_kartu_peserta_praktikum.py` sampai `Soal_5_arsip_peserta_praktikum.py` (jawaban), gambar `gambar_soal_1.png` sampai `gambar_soal_5.png` (kode dan hasil uji terminal), dan file ini (penjelasan lengkap).

# 1. Pendahuluan

Laporan ini menjelaskan lima program Python untuk MID Algoritma dan Pemrograman. Setiap program mengikuti flowchart pada soal, diuji dengan seluruh data uji yang diberikan, dan hanya memakai perintah yang sudah dipelajari pada materi Minggu 1 sampai Minggu 5. Setiap berkas sumber (`Soal_1_kartu_peserta_praktikum.py` sampai `Soal_5_arsip_peserta_praktikum.py`) memuat komentar NIM dan nama pada tiga baris pertamanya.

## 1.1 Perintah yang dipakai dan asal materinya


| Perintah / simbol | Fungsi singkat | Materi |
|---|---|---|
| `#` | Komentar; baris ini tidak dijalankan Python | Minggu 1 |
| `=` | Menyimpan nilai ke variabel (penugasan) | Minggu 1 dan 2 |
| `+`  `-`  `*`  `/` | Operator aritmatika; `+` pada string = penggabungan, `*` pada string = pengulangan | Minggu 2 dan 3 |
| `"..."` dan `'...'` | Tanda kutip penanda string | Minggu 1 dan 3 |
| `[i]`  `[a:b]`  `[-3:]` | Indeks dan slicing (potong) string atau list | Minggu 3 dan 5 |
| `.strip()` `.title()` `.upper()` `.join()` | Metode string | Minggu 3 |
| `len()` | Menghitung panjang string/jumlah elemen list | Minggu 3 |
| `input()`  `int()`  `float()` | Meminta masukan dari pengguna (hasilnya string) dan mengubahnya menjadi bilangan bulat/desimal | Minggu 3 |
| `print()` dengan `end=` | Menampilkan keluaran dan mengatur penutup baris | Minggu 4 |
| `\n` | Karakter baris baru (escape character) | Minggu 3 dan 4 |
| f-string `f"{x:<10}"`, `{x:>10.2f}` | Menyisipkan nilai, rata kiri/kanan, dua desimal | Minggu 4 |
| `if ... else` | Percabangan; blok dibentuk indentasi 4 spasi | Minggu 1 (blok if) |
| `>=` | Operator pembanding "lebih besar atau sama dengan" | Minggu 1 (contoh `5 > 3`) |
| tuple `( , )` | Kumpulan data tetap yang tidak dapat diubah | Minggu 5 |
| list `[ , ]`, `.append()` `.insert()` `.pop()` | Kumpulan data berurutan yang dapat diubah | Minggu 5 |
| `for ... in ...:` | Perulangan atas elemen list | Minggu 5 (contoh menulis file) |
| `with open(...) as f:` mode `w` `a` `r` | Menulis, menambah, dan membaca file teks | Minggu 5 |

## 1.2 Cara menjalankan

- Simpan kelima berkas dalam satu folder, buka folder itu di VS Code (Minggu 1).
- Buka terminal, lalu jalankan misalnya `python Soal_1_kartu_peserta_praktikum.py` (di macOS/Linux: `python3 Soal_1_kartu_peserta_praktikum.py`).
- Program meminta data lewat `input()` sesuai kotak "Masukan" pada flowchart. Ketik data uji lalu tekan Enter. Program dijalankan sekali untuk setiap data uji.

## 1.3 Cara pengujian

Setiap data uji pada soal (A, B, dan C bila ada) diketik secara manual ketika program meminta masukan, lalu program dijalankan ulang untuk data uji berikutnya. Pada cuplikan terminal, teks yang mengikuti titik dua pada baris prompt (misalnya `Masukkan nama   : ...`) adalah data yang diketik pengguna, sedangkan baris sisanya adalah keluaran program. Dengan cara ini program mengikuti flowchart apa adanya: tepat satu `if-else` pada Soal 2, tepat satu loop pada Soal 3, dan tanpa loop pada Soal 4.

**Mengapa tidak ada pengecekan input yang salah?** Flowchart tidak memuat percabangan pemeriksaan, dan soal menyatakan syarat datanya (NIM minimal tiga karakter tanpa spasi, harga tidak negatif, jumlah positif, nilai 0 sampai 100) sebagai asumsi, sehingga program hanya perlu memproses data yang valid.

# 2. Soal 1 - Kartu Peserta Praktikum

**Tujuan:** membersihkan data nama, NIM, dan kelas, membentuk kode peserta, lalu menampilkan empat data dengan label sejajar.

## 2.1 Langkah algoritma (sesuai flowchart)

1. Mulai, lalu masukan `nama`, `nim` (string), dan `kelas`.
2. `nama = nama.strip().title()` dan `kelas = kelas.strip().upper()`.
3. `kode = kelas + "-" + nim[-3:]`.
4. Tampilkan nama, NIM, kelas, dan kode dengan label rapi, lalu selesai.

## 2.2 Kode program dan hasil

![Kode dan hasil uji Soal 1](gambar_soal_1.png)

*Gambar: kode (tangkapan layar editor) dan hasil uji dari terminal untuk Soal 1*

**Kode Soal_1_kartu_peserta_praktikum.py**

```python
# NIM  : 22615089
# Nama : Mazlan
# MID Algoritma dan Pemrograman - Soal 1: Kartu Peserta Praktikum

nama = input("Masukkan nama   : ")
nim = input("Masukkan NIM    : ")
kelas = input("Masukkan kelas  : ")

nama = nama.strip().title()
kelas = kelas.strip().upper()
kode = kelas + "-" + nim[-3:]

print()
print("===== KARTU PESERTA PRAKTIKUM =====")
print(f"{'Nama':<6}: {nama}")
print(f"{'NIM':<6}: {nim}")
print(f"{'Kelas':<6}: {kelas}")
print(f"{'Kode':<6}: {kode}")
```

**Hasil menjalankan dengan masukan data Uji A**

```text
$ python Soal_1_kartu_peserta_praktikum.py
Masukkan nama   :   ayu putri  
Masukkan NIM    : 024005
Masukkan kelas  :  sti-a 

===== KARTU PESERTA PRAKTIKUM =====
Nama  : Ayu Putri
NIM   : 024005
Kelas : STI-A
Kode  : STI-A-005
```

**Hasil menjalankan dengan masukan data Uji B**

```text
$ python Soal_1_kartu_peserta_praktikum.py
Masukkan nama   :  bUDI santoso 
Masukkan NIM    : 024012
Masukkan kelas  :  sti-b 

===== KARTU PESERTA PRAKTIKUM =====
Nama  : Budi Santoso
NIM   : 024012
Kelas : STI-B
Kode  : STI-B-012
```

## 2.3 Penjelasan kode

### a) Komentar identitas dan penanda uji

Baris yang diawali `#` adalah komentar. Python mengabaikannya, tetapi manusia (dosen) dapat membacanya. Tiga baris pertama berisi NIM dan nama sesuai ketentuan soal nomor 4. Simbol `#` dipilih karena itulah satu-satunya cara Python menandai komentar satu baris.

### b) Masukan: `nama`, `nim`, `kelas`

`nama = input("Masukkan nama   : ")` terdiri dari dua bagian. `input(...)` menampilkan teks di dalam kurung sebagai petunjuk (*prompt*), menunggu pengguna mengetik, lalu mengembalikan apa yang diketik **selalu sebagai string** (materi Minggu 3). Tanda `=` **menyimpan** hasilnya ke variabel `nama` (bukan "sama dengan" seperti dalam matematika). Teks petunjuk memakai tanda kutip ganda karena berupa string; spasi di dalamnya hanya untuk merapikan tampilan prompt.

**Mengapa `nim` tidak dibungkus `int()`?** Soal meminta NIM sebagai string. NIM adalah identitas, bukan bilangan untuk dihitung, dan angka nol di depan harus tetap ada. Jika diubah dengan `int()`, `024005` menjadi `24005` (nol hilang). Karena `input()` sudah menghasilkan string, cukup disimpan apa adanya. String juga dapat dipotong dengan slicing, yang diperlukan untuk mengambil tiga karakter terakhir.

`input()` menyimpan semua yang diketik **termasuk spasi di awal dan akhir** (misalnya `"  ayu putri  "`). Karena itulah langkah berikutnya memerlukan `.strip()`.

### c) Membersihkan nama dan kelas

`nama = nama.strip().title()` terdiri dari dua metode yang dirantai dan dijalankan dari kiri ke kanan:

- `.strip()` menghapus spasi di awal dan akhir teks, sehingga `"  ayu putri  "` menjadi `"ayu putri"`. Spasi di tengah tidak ikut dihapus.
- `.title()` mengubah huruf pertama setiap kata menjadi huruf besar dan sisanya kecil: `"ayu putri"` menjadi `"Ayu Putri"`. Pada Uji B, `"bUDI santoso"` yang huruf besar-kecilnya acak menjadi `"Budi Santoso"`, karena `.title()` juga mengecilkan huruf selain huruf pertama.

Urutannya penting: `.strip()` lebih dulu supaya yang diubah sudah bersih. Hasilnya **harus ditugaskan kembali** ke variabel (`nama = ...`) karena string bersifat *immutable* (tidak bisa diubah langsung, materi Minggu 3). Jika hanya menulis `nama.strip()` tanpa `nama =`, variabel `nama` tidak berubah.

`kelas = kelas.strip().upper()` bekerja sama, tetapi `.upper()` mengubah **semua** huruf menjadi huruf besar, sehingga `" sti-a "` menjadi `"STI-A"`. Soal meminta `upper()` untuk kelas dan `title()` untuk nama karena nama diri ditulis kapital di awal kata, sedangkan kode kelas ditulis kapital semua.

### d) Membentuk kode peserta

`kode = kelas + "-" + nim[-3:]`

- Tanda `+` pada string berarti **penggabungan** (*concatenation*), bukan penjumlahan. `"STI-A" + "-" + "005"` menghasilkan `"STI-A-005"`.
- `"-"` ditulis dalam tanda kutip karena tanda hubung di sini adalah teks yang disisipkan, bukan operator pengurangan.
- `nim[-3:]` adalah *slicing*. Indeks negatif menghitung dari belakang: `-1` karakter terakhir, `-3` karakter ketiga dari belakang. Titik dua `:` setelah `-3` tanpa angka akhir berarti "sampai ujung string". Maka `"024005"[-3:]` menghasilkan `"005"`.
- Mengapa bukan `nim[3:]`? Itu hanya benar jika NIM tepat enam karakter. `nim[-3:]` selalu mengambil tiga karakter terakhir berapa pun panjang NIM, dan inilah alasan soal mensyaratkan NIM minimal tiga karakter.

### e) Menampilkan data dengan label sejajar

`print(f"{'Nama':<6}: {nama}")`

- Awalan `f` sebelum tanda kutip membuat string menjadi **f-string**, yaitu string yang boleh memuat variabel atau nilai di dalam kurung kurawal `{ }`.
- `{nama}` diganti dengan isi variabel `nama`.
- `{'Nama':<6}` menampilkan teks `Nama` di **lebar 6 karakter**, `<` berarti rata kiri. Sisa ruang diisi spasi sehingga `Nama`, `NIM`, `Kelas`, dan `Kode` semuanya berhenti di kolom yang sama dan tanda `:` setelahnya sejajar lurus. Label terpanjang (`Kelas`) 5 huruf, jadi lebar 6 sudah cukup.
- Teks `Nama` memakai **tanda kutip tunggal** `' '` karena f-string-nya sendiri diapit kutip ganda. Memakai kutip ganda lagi di dalamnya akan mengakhiri string terlalu cepat dan menyebabkan SyntaxError.
- `print()` kosong menampilkan satu baris kosong (karena `end` bawaannya `"\n"`), dipakai untuk memisahkan isian masukan dari kartu yang dicetak.

## 2.4 Verifikasi hasil


| Uji | nama sesudah dibersihkan | kelas | nim[-3:] | kode |
|---|---|---|---|---|
| A | `Ayu Putri` | `STI-A` | `005` | `STI-A-005` |
| B | `Budi Santoso` | `STI-B` | `012` | `STI-B-012` |

Hasil pada cuplikan output sama dengan tabel di atas. Prasyarat soal (NIM minimal tiga karakter, tanpa spasi) dipenuhi oleh kedua data uji sehingga program tidak perlu memeriksanya, sesuai flowchart yang tidak memuat percabangan.

# 3. Soal 2 - Nota Pembelian Paket Praktikum

**Tujuan:** menghitung subtotal dari tuple produk dan jumlah, memberi diskon 10% bila subtotal minimal Rp150.000 dengan satu `if-else`, lalu mencetak nota dua desimal.

## 3.1 Langkah algoritma (sesuai flowchart)

1. Masukan tuple `produk` (nama, harga) dan `jumlah`.
2. `subtotal = harga x jumlah`.
3. Jika `subtotal >= 150000` maka `diskon = 0.10 x subtotal`, jika tidak `diskon = 0`.
4. `bayar = subtotal - diskon`.
5. Tampilkan nota dengan nominal dua desimal.

## 3.2 Kode program dan hasil

![Kode dan hasil uji Soal 2](gambar_soal_2.png)

*Gambar: kode (tangkapan layar editor) dan hasil uji dari terminal untuk Soal 2*

**Kode Soal_2_nota_pembelian_paket_praktikum.py**

```python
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
```

**Hasil menjalankan dengan masukan data Uji A**

```text
$ python Soal_2_nota_pembelian_paket_praktikum.py
Masukkan nama paket : Paket Kabel
Masukkan harga      : 25000
Masukkan jumlah     : 5

===== NOTA PEMBELIAN =====
Paket     : Paket Kabel    
Jumlah    :               5
Harga     : Rp     25000.00
Subtotal  : Rp    125000.00
Diskon    : Rp         0.00
Bayar     : Rp    125000.00
```

**Hasil menjalankan dengan masukan data Uji B**

```text
$ python Soal_2_nota_pembelian_paket_praktikum.py
Masukkan nama paket : Paket Kabel
Masukkan harga      : 25000
Masukkan jumlah     : 6

===== NOTA PEMBELIAN =====
Paket     : Paket Kabel    
Jumlah    :               6
Harga     : Rp     25000.00
Subtotal  : Rp    150000.00
Diskon    : Rp     15000.00
Bayar     : Rp    135000.00
```

**Hasil menjalankan dengan masukan data Uji C**

```text
$ python Soal_2_nota_pembelian_paket_praktikum.py
Masukkan nama paket : Paket Sensor
Masukkan harga      : 37500.50
Masukkan jumlah     : 4

===== NOTA PEMBELIAN =====
Paket     : Paket Sensor   
Jumlah    :               4
Harga     : Rp     37500.50
Subtotal  : Rp    150002.00
Diskon    : Rp     15000.20
Bayar     : Rp    135001.80
```

## 3.3 Penjelasan kode

### a) Masukan dan tuple `produk`

`nama_paket = input(...)` mengambil nama paket sebagai string. `harga = float(input(...))` membungkus `input()` dengan `float()`: `input()` menghasilkan string (misalnya `"37500.50"`) sehingga tidak bisa dikalikan, maka `float()` mengubahnya menjadi bilangan desimal (materi Minggu 3). `float` dipilih, bukan `int`, karena harga bisa berpecahan seperti `37500.50` pada Uji C; `float` juga dapat menerima `25000` tanpa masalah. `jumlah = int(input(...))` memakai `int()` karena jumlah barang pasti bilangan bulat.

`produk = (nama_paket, harga)` membentuk **tuple**: dua nilai dipisah koma dan dibungkus kurung biasa `( )`. Soal meminta tuple karena nama dan harga suatu paket adalah data tetap yang tidak boleh berubah ketika transaksi diproses. Tuple tidak dapat diubah (*immutable*), sedangkan list dapat diubah (materi Minggu 5).

Nilai di dalam tuple diambil dengan indeks yang dimulai dari 0: `produk[0]` adalah nama paket dan `produk[1]` adalah harga.

### b) Subtotal

`subtotal = produk[1] * jumlah` memakai operator `*` (perkalian). Hasil disimpan di variabel `subtotal` agar bisa dipakai tiga kali: untuk dibandingkan, untuk menghitung diskon, dan untuk menghitung bayar.

### c) Satu if-else untuk diskon

- `if subtotal >= 150000:` menguji syarat. Operator `>=` berarti "lebih besar **atau sama dengan**". Soal berkata "minimal Rp150.000", artinya tepat Rp150.000 juga mendapat diskon. Jika ditulis `>`, Uji B (subtotal tepat 150000) akan salah karena tidak mendapat diskon. Karena itu Uji B adalah uji batas yang penting.
- Tanda titik dua `:` di akhir baris `if` dan `else` wajib: ia memberitahu Python bahwa baris-baris berikutnya adalah isi blok.
- Baris isi blok **menjorok 4 spasi** (indentasi). Di Python, indentasi bukan hiasan; ia yang menentukan baris mana milik `if` dan mana milik `else` (materi Minggu 1).
- `diskon = 0.10 * subtotal` : 10% sama dengan 0,10 (10 dibagi 100). Angka desimal ditulis dengan titik, bukan koma.
- `else:` dijalankan jika syarat tidak terpenuhi, sehingga `diskon = 0`. Kedua cabang sama-sama mengisi variabel `diskon`, jadi baris sesudahnya (`bayar = subtotal - diskon`) selalu punya nilai `diskon`. Baris ini tidak menjorok karena berada di luar blok, dijalankan setelah if-else selesai; persis seperti flowchart yang menyatukan kedua cabang sebelum kotak "bayar".

### d) Format keluaran

`print(f"{'Harga':<10}: Rp {produk[1]:>12.2f}")` dibaca bagian demi bagian:


| Bagian | Arti | Alasan dipilih |
|---|---|---|
| `{'Harga':<10}` | Teks `Harga` rata kiri, lebar 10 | Soal meminta nama/label rata kiri; lebar 10 muat untuk `Subtotal` (8 huruf) |
| `: Rp ` | Teks tetap setelah label | Memberi tanda titik dua sejajar dan satuan rupiah |
| `{produk[1]:>12.2f}` | `>` rata kanan, `12` lebar kolom, `.2f` dua angka di belakang koma | Angka rata kanan agar digit satuan, puluhan, dan seterusnya berada di kolom yang sama; `.2f` memenuhi syarat nominal dua desimal |
| `{produk[0]:<15}` | Nama paket rata kiri lebar 15 | Nama paket adalah teks sehingga rata kiri |
| `{jumlah:>15}` | Jumlah rata kanan lebar 15 | Jumlah adalah angka sehingga rata kanan, sejajar dengan nominal di bawahnya |

`f` pada `.2f` berarti *fixed-point* (bilangan desimal tetap). `.2f` bisa dipakai pada bilangan bulat juga: `25000` tampil sebagai `25000.00`. Format hanya mengubah **tampilan**; nilai variabel tidak berubah (materi Minggu 4). Pada Uji C, `0.10 * 150002.0` disimpan komputer sebagai nilai pecahan yang sangat dekat dengan 15000.2; `.2f` membulatkannya menjadi `15000.20` sehingga tampilan tetap rapi.

## 3.4 Verifikasi hasil


| Uji | Subtotal | subtotal >= 150000 ? | Diskon | Bayar |
|---|---|---|---|---|
| A | 25.000 x 5 = 125.000,00 | Tidak (`else`) | 0,00 | 125.000,00 |
| B | 25.000 x 6 = 150.000,00 | Ya, tepat batas (`if`) | 15.000,00 | 135.000,00 |
| C | 37.500,50 x 4 = 150.002,00 | Ya (`if`) | 15.000,20 | 135.001,80 |

Ketiga baris sesuai dengan output di atas (angka pada output memakai titik desimal dan tanpa pemisah ribuan, mengikuti format `.2f`). Uji A menguji cabang `else`, Uji B menguji batas tepat 150.000, dan Uji C menguji harga desimal.

# 4. Soal 3 - Rekap Nilai Praktikum

**Tujuan:** memproses tiga tuple (nama, tugas, kuis) dengan satu loop, menghitung nilai akhir (60% tugas + 40% kuis), menampilkan tabel, dan menghitung rata-rata kelas.

## 4.1 Langkah algoritma (sesuai flowchart)

1. Masukan list `data` berisi 3 tuple; `total = 0`.
2. Selama masih ada tuple belum diproses: ambil `(nama, tugas, kuis)` berikutnya, `akhir = 0.60 x tugas + 0.40 x kuis`, `total = total + akhir`, tampilkan satu baris tabel.
3. Setelah semua diproses: `rata = total / len(data)`, tampilkan rata-rata, selesai.

## 4.2 Kode program dan hasil

![Kode dan hasil uji Soal 3](gambar_soal_3.png)

*Gambar: kode (tangkapan layar editor) dan hasil uji dari terminal untuk Soal 3*

**Kode Soal_3_rekap_nilai_praktikum.py**

```python
# NIM  : 22615089
# Nama : Mazlan
# MID Algoritma dan Pemrograman - Soal 3: Rekap Nilai Praktikum

nama1 = input("Nama mahasiswa 1 : ")
tugas1 = float(input("Nilai tugas 1    : "))
kuis1 = float(input("Nilai kuis 1     : "))
nama2 = input("Nama mahasiswa 2 : ")
tugas2 = float(input("Nilai tugas 2    : "))
kuis2 = float(input("Nilai kuis 2     : "))
nama3 = input("Nama mahasiswa 3 : ")
tugas3 = float(input("Nilai tugas 3    : "))
kuis3 = float(input("Nilai kuis 3     : "))

data = [(nama1, tugas1, kuis1), (nama2, tugas2, kuis2), (nama3, tugas3, kuis3)]
total = 0

print()
print(f"{'Nama':<10}{'Tugas':>10}{'Kuis':>10}{'Akhir':>10}")
print("-" * 40)

for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir
    print(f"{nama:<10}{tugas:>10.2f}{kuis:>10.2f}{akhir:>10.2f}")

rata = total / len(data)
print("-" * 40)
print(f"{'Rata-rata nilai akhir kelas':<30}{rata:>10.2f}")
```

**Hasil menjalankan dengan masukan data Uji A**

```text
$ python Soal_3_rekap_nilai_praktikum.py
Nama mahasiswa 1 : Ayu
Nilai tugas 1    : 80
Nilai kuis 1     : 90
Nama mahasiswa 2 : Budi
Nilai tugas 2    : 75
Nilai kuis 2     : 85
Nama mahasiswa 3 : Citra
Nilai tugas 3    : 90
Nilai kuis 3     : 88

Nama           Tugas      Kuis     Akhir
----------------------------------------
Ayu            80.00     90.00     84.00
Budi           75.00     85.00     79.00
Citra          90.00     88.00     89.20
----------------------------------------
Rata-rata nilai akhir kelas        84.07
```

**Hasil menjalankan dengan masukan data Uji B**

```text
$ python Soal_3_rekap_nilai_praktikum.py
Nama mahasiswa 1 : Dinda
Nilai tugas 1    : 100
Nilai kuis 1     : 90
Nama mahasiswa 2 : Eko
Nilai tugas 2    : 60
Nilai kuis 2     : 70
Nama mahasiswa 3 : Fani
Nilai tugas 3    : 85
Nilai kuis 3     : 75

Nama           Tugas      Kuis     Akhir
----------------------------------------
Dinda         100.00     90.00     96.00
Eko            60.00     70.00     64.00
Fani           85.00     75.00     81.00
----------------------------------------
Rata-rata nilai akhir kelas        80.33
```

## 4.3 Penjelasan kode

### a) Masukan dan list berisi tuple

Sembilan baris `input()` meminta nama, nilai tugas, dan nilai kuis untuk tiga mahasiswa. Nama dibiarkan string, sedangkan nilai dibungkus `float(...)` agar dapat dikalikan dengan bobot (materi Minggu 3). Pengisian ini sengaja ditulis satu per satu, **bukan** memakai loop, karena soal hanya membolehkan **satu loop**, yaitu loop pemrosesan data pada flowchart.

`data = [(nama1, tugas1, kuis1), (nama2, tugas2, kuis2), (nama3, tugas3, kuis3)]` : tanda kurung siku `[ ]` membuat **list** (kumpulan berurutan), dan tiap catatan mahasiswa berupa **tuple** `( )` berisi tiga nilai. Pola "list berisi tuple" cocok karena satu list menampung banyak catatan, sementara satu tuple menjaga tiga data satu mahasiswa tetap utuh dalam urutan nama, tugas, kuis (materi Minggu 5).

### b) Variabel penampung `total = 0`

`total` adalah *akumulator*: wadah yang nilainya bertambah di setiap putaran. Ia harus diberi nilai awal `0` **sebelum** loop. Jika tidak, baris `total = total + akhir` akan gagal (`NameError`) karena `total` belum ada. Nilai awal harus ditulis di luar loop; jika di dalam, `total` akan kembali ke 0 setiap putaran dan hasil akhirnya salah.

### c) Satu loop `for`

- `for nama, tugas, kuis in data:` berarti: ambil elemen `data` satu per satu dari awal sampai habis. Setiap putaran, satu tuple diambil dan **dibongkar** (*unpacking*) ke tiga variabel sekaligus, yaitu elemen pertama ke `nama`, kedua ke `tugas`, ketiga ke `kuis`. Pola yang sama dipakai di materi Minggu 5 (`for nama, nilai in daftar`).
- Loop `for` dipilih karena jumlah data diketahui (isi list). Ia otomatis berhenti setelah tuple terakhir, persis kotak keputusan "Masih ada tuple belum diproses?" pada flowchart, tanpa perlu menghitung indeks manual.
- Tanda `:` di akhir baris `for` dan indentasi 4 spasi pada tiga baris di bawahnya menandai isi loop. Baris yang tidak menjorok (`rata = ...`) berada **di luar** loop sehingga hanya dijalankan sekali setelah semua tuple diproses.
- `akhir = 0.60 * tugas + 0.40 * kuis` : bobot 60% dan 40% ditulis sebagai 0,60 dan 0,40. Tidak perlu kurung karena `*` lebih diprioritaskan daripada `+` (materi Minggu 2), sehingga kedua perkalian dihitung dulu lalu dijumlahkan.
- `total = total + akhir` menambah nilai akhir mahasiswa ini ke jumlah sebelumnya. Penulisan setara yang lebih singkat adalah `total += akhir` (operator penugasan, Minggu 2).

### d) Tabel yang sejajar

- `print(f"{'Nama':<10}{'Tugas':>10}{'Kuis':>10}{'Akhir':>10}")` mencetak judul kolom. Kolom nama rata kiri (`<10`), tiga kolom angka rata kanan (`>10`) dengan lebar masing-masing 10, sehingga judul tepat berada di atas angkanya.
- `{tugas:>10.2f}` pada baris data memakai lebar dan perataan yang sama dengan judulnya, ditambah `.2f` agar tampil dua desimal (`80.00`). Karena lebar sama, kolom lurus ke bawah.
- `"-" * 40` adalah **pengulangan string** (materi Minggu 3): tanda `-` diulang 40 kali menjadi garis pembatas. Angka 40 berasal dari 4 kolom x 10 karakter.
- Baris tabel dicetak **di dalam loop** karena flowchart menampilkan data tiap mahasiswa pada setiap putaran, sedangkan judul dan garis dicetak sekali sebelum loop.

### e) Rata-rata kelas

`rata = total / len(data)` : `/` adalah pembagian biasa yang hasilnya desimal (materi Minggu 2). `len(data)` mengembalikan jumlah elemen list (3). Memakai `len(data)` lebih baik daripada menulis angka `3` langsung karena program tetap benar bila jumlah data berubah. Rata-rata dicetak dengan `{rata:>10.2f}`.

## 4.4 Verifikasi hasil (perhitungan manual)


| Uji | Nama | 0,60 x tugas | 0,40 x kuis | Nilai akhir |
|---|---|---|---|---|
| A | Ayu | 48,00 | 36,00 | 84,00 |
| A | Budi | 45,00 | 34,00 | 79,00 |
| A | Citra | 54,00 | 35,20 | 89,20 |
| A | **Rata-rata** |  |  | (84 + 79 + 89,2) / 3 = 252,2 / 3 = **84,07** |
| B | Dinda | 60,00 | 36,00 | 96,00 |
| B | Eko | 36,00 | 28,00 | 64,00 |
| B | Fani | 51,00 | 30,00 | 81,00 |
| B | **Rata-rata** |  |  | (96 + 64 + 81) / 3 = 241 / 3 = **80,33** |

Seluruh angka cocok dengan output di atas.

# 5. Soal 4 - Antrean Konsultasi Mahasiswa

**Tujuan:** mengelola antrean dengan `append()`, `insert()`, dan `pop()` sesuai urutan flowchart, lalu menampilkan hasil termasuk dua nama terdepan dengan slicing, tanpa loop.

## 5.1 Langkah algoritma (sesuai flowchart)

1. Masukan list `antrean`, `nama_baru`, `nama_prioritas`.
2. `antrean.append(nama_baru)`
3. `antrean.insert(0, nama_prioritas)`
4. `dilayani = antrean.pop(0)`
5. Tampilkan `dilayani`, `antrean`, `len(antrean)`, dan `antrean[:2]`.

## 5.2 Kode program dan hasil

![Kode dan hasil uji Soal 4](gambar_soal_4.png)

*Gambar: kode (tangkapan layar editor) dan hasil uji dari terminal untuk Soal 4*

**Kode Soal_4_antrean_konsultasi_mahasiswa.py**

```python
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
```

**Hasil menjalankan dengan masukan data Uji A**

```text
$ python Soal_4_antrean_konsultasi_mahasiswa.py
Antrean ke-1    : Andi
Antrean ke-2    : Budi
Antrean ke-3    : Citra
Nama baru       : Dinda
Nama prioritas  : Eko

Dilayani        : Eko
Sisa antrean    : ['Andi', 'Budi', 'Citra', 'Dinda']
Jumlah tersisa  : 4
Dua terdepan    : ['Andi', 'Budi']
```

**Hasil menjalankan dengan masukan data Uji B**

```text
$ python Soal_4_antrean_konsultasi_mahasiswa.py
Antrean ke-1    : Fani
Antrean ke-2    : Gilang
Antrean ke-3    : Hana
Nama baru       : Indra
Nama prioritas  : Joko

Dilayani        : Joko
Sisa antrean    : ['Fani', 'Gilang', 'Hana', 'Indra']
Jumlah tersisa  : 4
Dua terdepan    : ['Fani', 'Gilang']
```

## 5.3 Penjelasan kode

### a) Masukan dan mengapa list, bukan tuple?

Lima baris `input()` meminta tiga nama antrean awal, `nama_baru`, dan `nama_prioritas`. Semuanya berupa nama sehingga tidak perlu `int()` atau `float()`. `antrean = [nama1, nama2, nama3]` kemudian membentuk list antrean awal.

Antrean berubah terus: orang datang dan orang dilayani. Karena itu dipakai **list** `[ ]`, yang dapat diubah. Tuple tidak punya `append`, `insert`, maupun `pop` karena isinya tidak boleh berubah (materi Minggu 5). Setiap nama adalah string.

### b) Tiga metode list dan urutannya

- `antrean.append(nama_baru)` menambah elemen di **paling belakang** list. Tanda titik `.` artinya "jalankan metode ini milik list `antrean`". Ini cocok untuk orang yang baru datang, karena antrean normal bertambah dari belakang.
- `antrean.insert(0, nama_prioritas)` menyisipkan elemen pada posisi tertentu. Argumen pertama `0` adalah **indeks tujuan** (posisi paling depan, karena indeks dimulai dari 0) dan argumen kedua adalah nilai yang disisipkan. Elemen lama otomatis bergeser satu posisi ke belakang, jadi urutan tetap terjaga. Inilah yang membedakannya dari `append`.
- `dilayani = antrean.pop(0)` menghapus elemen pada indeks `0` **sekaligus mengembalikan nilainya**, yang ditangkap oleh variabel `dilayani`. Angka `0` wajib ditulis. `pop()` tanpa argumen menghapus elemen **terakhir**, sehingga yang dilayani justru orang di belakang, dan itu salah untuk antrean.

**Urutan menentukan hasil.** Prioritas disisipkan di depan *sebelum* `pop(0)`; oleh karena itu orang prioritas (Eko) yang dilayani. Jika urutan `insert` dan `pop` ditukar, Andi yang dilayani, dan Eko baru masuk setelahnya.

### c) Menelusuri isi list (Uji A)


| Langkah | Isi antrean sesudahnya | dilayani |
|---|---|---|
| Awal | `['Andi', 'Budi', 'Citra']` | - |
| `append("Dinda")` | `['Andi', 'Budi', 'Citra', 'Dinda']` | - |
| `insert(0, "Eko")` | `['Eko', 'Andi', 'Budi', 'Citra', 'Dinda']` | - |
| `pop(0)` | `['Andi', 'Budi', 'Citra', 'Dinda']` | `'Eko'` |

### d) Menampilkan hasil

- `print("Dilayani        :", dilayani)` : `print()` dapat menerima beberapa nilai dipisah koma, dan secara bawaan mencetaknya dengan satu spasi di antaranya (argumen `sep`, Minggu 4). Spasi di dalam tanda kutip dipakai agar tanda `:` keempat baris berada pada kolom yang sama.
- `len(antrean)` memberi jumlah orang tersisa; di Uji A: 4 orang.
- `antrean[:2]` adalah **slicing**: dari awal (karena angka sebelum `:` dikosongkan) sampai sebelum indeks 2, yakni indeks 0 dan 1, sehingga dua nama terdepan. Indeks akhir tidak ikut diambil (materi Minggu 3 dan 5). Slicing menghasilkan list baru dan tidak mengubah `antrean`.
- Mencetak variabel list langsung memunculkan kurung siku dan tanda kutip, misalnya `['Andi', 'Budi']`. Itu memang tampilan list di Python.

Program ini tidak memakai loop, sesuai permintaan soal: ketiga operasi cukup dilakukan satu kali, berurutan dari atas ke bawah.

## 5.4 Verifikasi hasil


| Uji | Dilayani | Sisa antrean | Jumlah | Dua terdepan |
|---|---|---|---|---|
| A | Eko | `['Andi', 'Budi', 'Citra', 'Dinda']` | 4 | `['Andi', 'Budi']` |
| B | Joko | `['Fani', 'Gilang', 'Hana', 'Indra']` | 4 | `['Fani', 'Gilang']` |

# 6. Soal 5 - Arsip Peserta Praktikum

**Tujuan:** menyimpan daftar peserta ke `peserta_praktikum.txt`: tiga nama awal dengan mode `w`, satu nama tambahan dengan mode `a`, lalu membaca seluruh isi dengan mode `r`.

## 6.1 Langkah algoritma (sesuai flowchart)

1. Masukan `peserta_awal` (3 nama) dan `peserta_baru`.
2. Susun teks awal: satu nama per baris, termasuk `\n` setelah nama terakhir.
3. Tulis teks awal ke file dengan mode `w`, lalu tutup file.
4. Tambahkan `peserta_baru + "\n"` dengan mode `a`, lalu tutup file.
5. Baca seluruh isi file dengan mode `r`, tampilkan ke layar, selesai.

## 6.2 Kode program dan hasil

![Kode dan hasil uji Soal 5](gambar_soal_5.png)

*Gambar: kode (tangkapan layar editor) dan hasil uji dari terminal untuk Soal 5*

**Kode Soal_5_arsip_peserta_praktikum.py**

```python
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
```

**Hasil menjalankan dengan masukan data Uji A**

```text
$ python Soal_5_arsip_peserta_praktikum.py
Peserta awal ke-1 : Ayu
Peserta awal ke-2 : Budi
Peserta awal ke-3 : Citra
Peserta baru      : Dinda

Isi peserta_praktikum.txt:
Ayu
Budi
Citra
Dinda
```

**Hasil menjalankan dengan masukan data Uji B**

```text
$ python Soal_5_arsip_peserta_praktikum.py
Peserta awal ke-1 : Eko
Peserta awal ke-2 : Fani
Peserta awal ke-3 : Gilang
Peserta baru      : Hana

Isi peserta_praktikum.txt:
Eko
Fani
Gilang
Hana
$ cat -A peserta_praktikum.txt
Eko$
Fani$
Gilang$
Hana$
```

## 6.3 Penjelasan kode

### a) Masukan

Empat baris `input()` meminta tiga nama peserta awal dan satu `peserta_baru`; semuanya string sehingga langsung dipakai. `peserta_awal = [nama1, nama2, nama3]` mengumpulkan tiga nama awal menjadi list agar dapat digabung dengan `join()`.

### b) Menyusun teks awal dengan `join()`

`teks_awal = "\n".join(peserta_awal) + "\n"`

- `"\n"` adalah *escape character* untuk **baris baru**. Garis miring terbalik `\` memberi tahu Python bahwa karakter sesudahnya bukan huruf `n` biasa, melainkan perintah "pindah baris" (materi Minggu 3 dan 4).
- `"\n".join(peserta_awal)` menggabungkan semua elemen list dengan `"\n"` **di antara** elemen. Untuk `["Ayu", "Budi", "Citra"]` hasilnya `"Ayu\nBudi\nCitra"`. Metode `join` dipakai pada string pemisah, dan list diberikan di dalam kurung. Soal secara eksplisit membolehkan `join()`, dan cara ini lebih ringkas daripada menulis tiga `+ "\n"`.
- `join` hanya menaruh pemisah di **antara** elemen, sehingga nama terakhir belum diikuti baris baru. Karena soal mewajibkan newline setelah nama terakhir, ditambahkan `+ "\n"` di ujung. Hasil akhirnya `"Ayu\nBudi\nCitra\n"`.

### c) Menulis dengan mode `w`

`with open("peserta_praktikum.txt", "w", encoding="utf-8") as f:`


| Bagian | Arti dan alasan |
|---|---|
| `open(...)` | Membuka (atau membuat) berkas bernama `peserta_praktikum.txt` di folder tempat program dijalankan. |
| `"w"` | Mode **write**: membuat file baru, dan jika sudah ada, **mengosongkan isi lamanya** sebelum menulis. Karena itu setiap uji "dimulai ulang": Uji B tidak membawa nama dari Uji A. |
| `encoding="utf-8"` | Aturan penyimpanan huruf. UTF-8 dipilih (diminta soal) agar nama berhuruf khusus tetap tersimpan benar dan berkas terbaca sama di komputer mana pun. |
| `with ... as f` | Memakai `f` sebagai nama pegangan file selama blok berjalan, dan **menutup file otomatis** begitu blok selesai. Ini yang memenuhi kotak flowchart "lalu tutup file" tanpa perlu menulis `close()`. |
| `:` dan indentasi | Seperti `if` dan `for`, baris `f.write(...)` menjorok 4 spasi karena termasuk isi blok `with`. |

`f.write(teks_awal)` menulis seluruh teks awal ke file. Berbeda dengan `print`, `write` **tidak** menambah baris baru otomatis; karena itulah `\n` harus kita sediakan sendiri.

### d) Menambah dengan mode `a`

`with open("peserta_praktikum.txt", "a", encoding="utf-8") as f:` lalu `f.write(peserta_baru + "\n")`. Mode `"a"` (*append*) membuka file dan menulis di **bagian akhir** tanpa menghapus isi lama, sehingga tiga nama awal tetap ada dan nama keempat menyusul. `+ "\n"` menggabungkan nama dengan baris baru sehingga nama ini juga memiliki newline di belakangnya, sesuai flowchart. Kalau mode `"w"` dipakai di langkah ini, tiga nama awal akan hilang.

### e) Membaca dengan mode `r`

`with open("peserta_praktikum.txt", "r", encoding="utf-8") as f:` lalu `isi = f.read()`. Mode `"r"` (*read*) hanya membaca. `f.read()` mengambil **seluruh isi file sebagai satu string** dan disimpan di variabel `isi`. Isi dibaca di dalam blok `with` karena di luar blok file sudah tertutup.

### f) Menampilkan dengan `end=""`

`print(isi, end="")` : variabel `isi` sudah berakhir dengan `\n` (baris baru milik nama terakhir). `print()` biasanya menambah `\n` sendiri karena nilai bawaan `end` adalah `"\n"`; tanpa `end=""` akan muncul satu baris kosong tambahan. Dengan `end=""`, penutup diganti string kosong sehingga tidak ada baris kosong liar (materi Minggu 4 dan 5). Baris kosong sebelum judul "Isi peserta_praktikum.txt:" dibuat sengaja oleh `print()` yang berdiri sendiri.

## 6.4 Verifikasi hasil


| Uji | Isi berkas akhir (setiap nama satu baris, diakhiri newline) |
|---|---|
| A | `Ayu`, `Budi`, `Citra`, `Dinda` |
| B | `Eko`, `Fani`, `Gilang`, `Hana` (tanpa sisa nama Uji A karena mode `w`) |

Isi berkas di atas membuktikan bahwa setiap nama, termasuk `Hana` sebagai nama terakhir, diakhiri tanda `$` (newline), sesuai ketentuan soal.

# 7. Kesimpulan

Kelima program berhasil dijalankan dan menghasilkan keluaran yang sesuai dengan perhitungan manual untuk semua data uji. Setiap program mengikuti urutan flowchart soal: Soal 1 memakai metode string dan slicing, Soal 2 memakai tuple dan satu `if-else`, Soal 3 memakai satu loop `for` pada list berisi tuple, Soal 4 memakai `append()`, `insert()`, `pop()` tanpa loop, dan Soal 5 memakai `with open` dengan mode `w`, `a`, dan `r`. Data dimasukkan lewat `input()` sesuai flowchart. Seluruh format keluaran memakai f-string dengan perataan `<` dan `>` serta `.2f`, dan tidak ada perintah di luar materi Minggu 1 sampai 5 yang digunakan.

# Tugas 3: Perulangan (Loops)

## Tujuan Pembelajaran
Setelah menyelesaikan tugas ini, mahasiswa diharapkan mampu:
- Memahami dan mengimplementasikan berbagai jenis loop (for, while)
- Menggunakan nested loop untuk menyelesaikan masalah kompleks
- Menerapkan konsep break dan continue dengan tepat
- Mengoptimalkan kode menggunakan list comprehension
- Menyelesaikan masalah algoritma sederhana dengan perulangan

## Bagian A: Konsep Dasar (20 poin)

### Soal 1 (10 poin)
Jelaskan perbedaan antara:
a. for loop dan while loop, kapan sebaiknya menggunakan masing-masing?
b. break dan continue, berikan contoh penggunaannya
c. range(5), range(1,6), dan range(1,10,2)

### Soal 2 (10 poin)
Analisis kode berikut dan prediksi outputnya:

```python
for i in range(3):
    for j in range(3):
        if i == j:
            continue
        print(f"i={i}, j={j}")
    print("---")
```

Jelaskan mengapa output seperti itu dan bagaimana alur eksekusinya.

## Bagian B: Implementasi Dasar (30 poin)

### Soal 3: Generator Pola (10 poin)
Buatlah program yang menghasilkan pola-pola berikut menggunakan nested loop:

a. Pola segitiga angka:
```
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
```

b. Pola segitiga bintang terbalik:
```
*****
 ****
  ***
   **
    *
```

c. Pola berlian:
```
  *
 ***
*****
 ***
  *
```

### Soal 4: Kalkulator Statistik (10 poin)
Buatlah program yang:
- Meminta user memasukkan berapa banyak angka yang akan diinput
- Menggunakan loop untuk mengumpulkan semua angka
- Menghitung dan menampilkan:
  - Jumlah total
  - Rata-rata
  - Nilai minimum dan maksimum
  - Berapa banyak angka genap dan ganjil

### Soal 5: Validasi Input dengan Loop (10 poin)
Buatlah program login sederhana yang:
- Meminta username dan password
- Jika salah, beri kesempatan maksimal 3 kali
- Jika berhasil login, tampilkan menu sederhana
- Jika gagal 3 kali, program terkunci

Credentials yang benar:
- Username: "admin" atau "user"
- Password: "password123"

## Bagian C: Aplikasi Menengah (30 poin)

### Soal 6: Game Tebak Angka (15 poin)
Buatlah game tebak angka dengan fitur:
- Komputer memilih angka random antara 1-100
- User punya maksimal 7 kesempatan menebak
- Berikan petunjuk "terlalu besar" atau "terlalu kecil"
- Hitung skor berdasarkan berapa kali tebakan (semakin sedikit semakin bagus)
- Tanyakan apakah mau bermain lagi
- Simpan high score (skor terbaik)

### Soal 7: Sistem Kasir Sederhana (15 poin)
Buatlah program kasir dengan fitur:
- Menu barang dengan harga:
  - Nasi Goreng: Rp 15.000
  - Mie Ayam: Rp 12.000
  - Es Teh: Rp 3.000
  - Es Jeruk: Rp 4.000
  - Ayam Bakar: Rp 20.000

- User bisa memilih barang dan jumlahnya berulang kali
- Tampilkan struk belanja lengkap
- Hitung total harga 
- Berikan diskon 10% jika belanja di atas Rp 50.000
- Terima pembayaran dan hitung kembalian

## Bagian D: Algoritma dan Optimasi (20 poin)

### Soal 8: Bilangan Prima (10 poin)
Buatlah program yang:
a. Mengecek apakah suatu bilangan adalah bilangan prima
b. Menampilkan semua bilangan prima dari 1 sampai N (N diinput user)
c. Mencari bilangan prima ke-n (misalnya bilangan prima ke-10 adalah 29)

### Soal 9: List Comprehension Challenge (10 poin)
Ubah kode berikut menggunakan list comprehension:

a. Kode awal:
```python
hasil = []
for i in range(1, 21):
    if i % 2 == 0:
        hasil.append(i ** 2)
```

b. Kode awal:
```python
data = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
rataan = []
for baris in data:
    total = 0
    for angka in baris:
        total += angka
    rataan.append(total / len(baris))
```

c. Buatlah list comprehension untuk menghasilkan:
   - Semua kombinasi (x, y) dimana x dari 1-3 dan y dari 1-3, tapi x != y
   - Kata-kata yang panjangnya lebih dari 5 huruf dari list:
     ["python", "java", "javascript", "go", "rust", "typescript"]

## Bonus: Soal Tantangan (Extra 10 poin)

### Soal 10: Spiral Matrix
Buatlah program yang menghasilkan spiral matrix berukuran n×n.

Contoh untuk n=4:
```
 1  2  3  4
12 13 14  5
11 16 15  6
10  9  8  7
```

Angka dimulai dari 1 di pojok kiri atas, bergerak ke kanan, lalu ke bawah, ke kiri, ke atas, dan seterusnya membentuk spiral.

## Template Struktur Program

```python
def main():
    print("=== JUDUL PROGRAM ===")
    
    # Input section
    
    # Processing dengan loop
    
    # Output section
    
if __name__ == "__main__":
    main()
```

## Petunjuk Teknis

### 1. Best Practices:
- Gunakan nama variabel yang deskriptif
- Tambahkan komentar untuk logic yang kompleks
- Pisahkan concerns (input, processing, output)
- Handle edge cases (input kosong, nol, negatif)

### 2. Error Handling:
```python
try:
    angka = int(input("Masukkan angka: "))
except ValueError:
    print("Input harus berupa angka!")
```

### 3. Format Output yang Rapi:
```python
print(f"Total: Rp {total:,}")  # Rp 15,000
print(f"Rata-rata: {rata:.2f}")  # 85.50
```

### 4. Optimasi Loop:
- Hindari loop dalam loop jika tidak perlu
- Gunakan break untuk keluar dari loop lebih awal
- Pertimbangkan list comprehension untuk operasi sederhana

## Contoh Output yang Diharapkan

```
=== GAME TEBAK ANGKA ===
Saya sudah memilih angka antara 1-100
Anda punya 7 kesempatan untuk menebak!

Tebakan ke-1: 50
Terlalu besar!

Tebakan ke-2: 25  
Terlalu kecil!

Tebakan ke-3: 37
Selamat! Anda berhasil menebak angka 37 dalam 3 kali tebakan.
Skor Anda: 140 poin

Ingin bermain lagi? (y/n): y
```

## Rubrik Penilaian

| Aspek | Excellent (A) | Good (B) | Fair (C) | Poor (D) |
|-------|---------------|----------|----------|----------|
| **Logic & Algorithm** | Loop works perfectly, efficient solution | Minor logic issues, mostly correct | Basic functionality works | Major logic errors |
| **Code Quality** | Clean, well-commented, proper structure | Good structure, some comments | Basic structure, minimal comments | Poor structure, no comments |
| **Problem Solving** | Creative solutions, handles edge cases | Good problem solving approach | Basic problem solving | Minimal problem solving |
| **Output Format** | Professional, user-friendly interface | Good formatting, clear output | Basic formatting | Poor or confusing output |

## Pengumpulan dan Deadline

**Deadline:** 10 hari setelah tugas diberikan

**Format Pengumpulan:**
- Satu file Python untuk setiap soal ATAU
- Satu file lengkap dengan function terpisah untuk setiap soal
- Nama file: `tugas3_[nama]_[nim].py`
- Atau dalam folder: `tugas3_[nama]_[nim]/`

**Yang Harus Disertakan:**
- Kode program yang bisa dijalankan tanpa error
- Komentar penjelasan untuk bagian yang kompleks
- Screenshot output untuk minimal 2 soal
- (Opsional) Video demo program yang dibuat

## Tips Sukses

1. **Mulai dari yang mudah:** Kerjakan soal yang paling mudah dulu untuk membangun momentum
2. **Test bertahap:** Jangan tunggu selesai semua untuk test program
3. **Baca dengan teliti:** Pastikan paham requirement sebelum coding
4. **Debug systematic:** Jika ada error, cek satu per satu bagian kode
5. **Ask for help:** Jangan ragu bertanya jika stuck, tapi tetap usaha dulu

## Pesan Penutup

Perulangan adalah fondasi penting dalam programming. Dengan menguasai konsep ini, kalian akan bisa menyelesaikan berbagai masalah kompleks dengan elegant. Ingat, programming bukan hanya tentang syntax, tapi juga problem solving dan logical thinking.

Selamat mengerjakan dan semoga sukses! 🚀

---
*"The only way to learn programming is by programming." - Anonymous*
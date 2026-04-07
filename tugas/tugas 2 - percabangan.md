# Tugas 2: Percabangan (Conditional Statements)

## Tujuan Pembelajaran
Setelah mengerjakan tugas ini, diharapkan mahasiswa dapat:
- Memahami konsep percabangan dalam pemrograman
- Menggunakan if, elif, dan else dengan tepat
- Menggabungkan berbagai kondisi dengan operator logika
- Menyelesaikan masalah nyata dengan struktur percabangan

## Bagian A: Soal Teori (25 poin)

### Soal 1 (10 poin)
Jelaskan perbedaan antara:
a. if dan elif
b. Operator == dan operator =
c. Operator and dan operator or

Berikan contoh penggunaan masing-masing!

### Soal 2 (15 poin)
Analisis kode berikut dan jelaskan output yang akan dihasilkan:

```python
nilai = 85
absen = 12

if nilai >= 80 and absen <= 3:
    grade = "A"
elif nilai >= 70 and absen <= 5:
    grade = "B" 
elif nilai >= 60:
    grade = "C"
else:
    grade = "D"
    
print(f"Grade: {grade}")
```

Jelaskan mengapa hasilnya seperti itu dan apa yang terjadi jika nilai absen diubah menjadi 2?

## Bagian B: Soal Praktik (75 poin)

### Soal 3: Sistem Penilaian Mahasiswa (20 poin)
Buatlah program yang menentukan grade mahasiswa berdasarkan:
- Nilai UTS (30%)
- Nilai UAS (40%)
- Nilai Tugas (20%)
- Kehadiran (10%)

Kriteria grade:
- A: Nilai akhir >= 85 dan kehadiran >= 80%
- B: Nilai akhir >= 70 dan kehadiran >= 75%
- C: Nilai akhir >= 60 dan kehadiran >= 70%
- D: Nilai akhir >= 50
- E: Nilai akhir < 50

Program harus:
- Meminta input semua komponen nilai
- Menghitung nilai akhir
- Menentukan grade
- Memberikan keterangan lulus/tidak lulus (minimal C untuk lulus)

### Soal 4: Kalkulator Gaji Karyawan (25 poin)
Buatlah program penghitung gaji karyawan dengan ketentuan:

**Gaji Pokok berdasarkan Golongan:**
- A: Rp 5.000.000
- B: Rp 4.000.000
- C: Rp 3.000.000

**Tunjangan:**
- Tunjangan keluarga: 10% dari gaji pokok (jika sudah menikah)
- Tunjangan transport: Rp 500.000 (jika tinggal jauh dari kantor)
- Tunjangan prestasi: 15% dari gaji pokok (jika penilaian kinerja "Excellent")

**Potongan:**
- Pajak PPh 21: 5% dari total gaji sebelum potongan
- BPJS: 2% dari gaji pokok
- Keterlambatan: Rp 50.000 per hari terlambat (maksimal 10 hari)

Program harus menampilkan rincian lengkap gaji dan total yang diterima.

### Soal 5: Game Batu Gunting Kertas (15 poin)
Buatlah program game batu gunting kertas dengan fitur:
- Player vs Computer
- Computer memilih secara random
- Program menentukan pemenang
- Skor diakumulasi untuk beberapa ronde
- Player bisa memilih untuk bermain lagi atau berhenti

Aturan:
- Batu mengalahkan gunting
- Gunting mengalahkan kertas  
- Kertas mengalahkan batu
- Jika sama, maka seri

### Soal 6: Sistem Parkir (15 poin)
Buatlah program sistem parkir dengan ketentuan:

**Tarif Parkir:**
- Motor: Rp 2.000 untuk 2 jam pertama, Rp 1.000 per jam berikutnya
- Mobil: Rp 5.000 untuk 2 jam pertama, Rp 2.000 per jam berikutnya
- Truck: Rp 10.000 untuk 2 jam pertama, Rp 5.000 per jam berikutnya

**Diskon:**
- Member: 20% diskon
- Parkir lebih dari 8 jam: 10% diskon tambahan
- Weekend (Sabtu/Minggu): tarif naik 20%

Program harus:
- Input jenis kendaraan, lama parkir, status member, dan hari
- Hitung tarif dasar
- Aplikasikan diskon dan kenaikan tarif weekend
- Tampilkan rincian pembayaran

## Petunjuk Pengerjaan

1. **Struktur Program:**
   - Gunakan input() untuk mengambil data dari user
   - Validasi input (pastikan user memasukkan data yang benar)
   - Gunakan percabangan yang efisien
   - Berikan output yang informatif

2. **Tips Coding:**
   - Gunakan variabel dengan nama yang jelas
   - Berikan komentar pada bagian penting
   - Test program dengan berbagai input
   - Tangani case edge (misalnya input yang tidak valid)

3. **Format Output:**
   - Tampilkan output dengan format yang rapi
   - Gunakan f-string atau format() untuk menampilkan angka dengan baik
   - Berikan informasi yang lengkap kepada user

## Contoh Format Output yang Diharapkan

```
=== SISTEM PENILAIAN MAHASISWA ===
Nama: Ahmad Budi
Nilai UTS: 80
Nilai UAS: 85
Nilai Tugas: 90  
Kehadiran: 85%

Nilai Akhir: 84.0
Grade: A
Status: LULUS

Selamat! Anda berhasil lulus dengan grade A.
```

## Kriteria Penilaian

1. **Ketepatan Logic (40%)**
   - Percabangan berjalan sesuai kondisi
   - Hasil output benar
   - Tidak ada error saat runtime

2. **Kualitas Kode (30%)**
   - Struktur kode rapi dan mudah dibaca
   - Penamaan variabel yang baik
   - Penggunaan komentar yang tepat

3. **User Experience (20%)**
   - Output informatif dan mudah dipahami
   - Handling input yang baik
   - Program user-friendly

4. **Kelengkapan Fitur (10%)**
   - Semua requirement terpenuhi
   - Fitur bonus jika ada

## Pengumpulan
- **Deadline:** 2 minggu setelah tugas diberikan
- **Naming:** tugas2_nama_nim.py atau folder tugas2_nama_nim/
- **Cara:** Upload ke sistem LMS
- **Format:** File pdf dan berikan link drive untuk pengumpulan file Python (.py)/ ipynb untuk setiap soal atau satu file lengkap

## Catatan Penting
- Pastikan semua program bisa dijalankan tanpa error
- Test dengan input yang bervariasi
- Jika ada yang tidak jelas, silakan bertanya
- Hindari plagiarisme, kerjakan dengan pemahaman sendiri
- Selamat mengerjakan dan semoga sukses!
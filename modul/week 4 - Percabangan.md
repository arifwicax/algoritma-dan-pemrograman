# Week 4 - Percabangan (Branching)

## Tujuan Pembelajaran
Setelah mempelajari materi ini, mahasiswa diharapkan dapat:
1. Memahami konsep percabangan dalam pemrograman
2. Menggunakan statement if, if-else, dan if-elif-else
3. Menerapkan operator logika dalam kondisi
4. Membuat program dengan struktur percabangan

## Pendahuluan

Percabangan adalah salah satu struktur kontrol dalam pemrograman yang memungkinkan program untuk membuat keputusan berdasarkan kondisi tertentu. Dengan percabangan, program dapat mengeksekusi blok kode yang berbeda tergantung pada apakah suatu kondisi bernilai True atau False.

## Konsep Dasar Percabangan

### 1. Statement IF

Statement IF adalah bentuk percabangan paling sederhana. Program akan mengeksekusi blok kode tertentu hanya jika kondisi yang diberikan bernilai True.

Sintaks:
```python
if kondisi:
    # blok kode yang dieksekusi jika kondisi True
```

Contoh:
```python
umur = 18
if umur >= 17:
    print("Anda sudah dapat memiliki SIM")
```

### 2. Statement IF-ELSE

IF-ELSE memungkinkan program untuk mengeksekusi blok kode alternatif ketika kondisi IF bernilai False.

Sintaks:
```python
if kondisi:
    # blok kode jika kondisi True
else:
    # blok kode jika kondisi False
```

Contoh:
```python
nilai = 75
if nilai >= 70:
    print("Selamat, Anda lulus!")
else:
    print("Maaf, Anda belum lulus")
```

### 3. Statement IF-ELIF-ELSE

IF-ELIF-ELSE memungkinkan program untuk memeriksa beberapa kondisi secara berurutan.

Sintaks:
```python
if kondisi1:
    # blok kode jika kondisi1 True
elif kondisi2:
    # blok kode jika kondisi2 True
elif kondisi3:
    # blok kode jika kondisi3 True
else:
    # blok kode jika semua kondisi False
```

Contoh:
```python
nilai = 85
if nilai >= 90:
    grade = "A"
elif nilai >= 80:
    grade = "B"
elif nilai >= 70:
    grade = "C"
elif nilai >= 60:
    grade = "D"
else:
    grade = "E"
print(f"Grade Anda: {grade}")
```

## Operator Perbandingan

Operator perbandingan digunakan untuk membandingkan nilai dan menghasilkan nilai boolean (True/False):

| Operator | Keterangan | Contoh |
|----------|------------|---------|
| == | Sama dengan | 5 == 5 (True) |
| != | Tidak sama dengan | 5 != 3 (True) |
| > | Lebih besar dari | 5 > 3 (True) |
| < | Lebih kecil dari | 3 < 5 (True) |
| >= | Lebih besar sama dengan | 5 >= 5 (True) |
| <= | Lebih kecil sama dengan | 3 <= 5 (True) |

## Operator Logika

Operator logika digunakan untuk menggabungkan beberapa kondisi:

### 1. AND (dan)
Menghasilkan True hanya jika kedua kondisi bernilai True.

```python
umur = 20
gaji = 5000000
if umur >= 18 and gaji >= 3000000:
    print("Anda memenuhi syarat untuk kredit")
```

### 2. OR (atau)
Menghasilkan True jika salah satu atau kedua kondisi bernilai True.

```python
hari = "sabtu"
libur = True
if hari == "minggu" or libur == True:
    print("Hari ini libur!")
```

### 3. NOT (tidak)
Membalik nilai boolean.

```python
hujan = False
if not hujan:
    print("Cuaca cerah, bisa pergi piknik")
```

## Tabel Kebenaran

### AND
| A | B | A and B |
|---|---|---------|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

### OR
| A | B | A or B |
|---|---|--------|
| True | True | True |
| True | False | True |
| False | True | True |
| False | False | False |

### NOT
| A | not A |
|---|-------|
| True | False |
| False | True |

## Percabangan Bersarang (Nested IF)

Percabangan dapat ditempatkan di dalam percabangan lain untuk membuat logika yang lebih kompleks.

```python
cuaca = "cerah"
suhu = 25

if cuaca == "cerah":
    if suhu > 20:
        print("Cuaca bagus untuk jalan-jalan")
    else:
        print("Cerah tapi agak dingin")
else:
    print("Cuaca kurang bagus")
```

## Contoh Kasus Penerapan

### Kasus 1: Menentukan Status Kelulusan
```python
# Input nilai mahasiswa
tugas = float(input("Masukkan nilai tugas (0-100): "))
uts = float(input("Masukkan nilai UTS (0-100): "))
uas = float(input("Masukkan nilai UAS (0-100): "))

# Hitung nilai akhir
nilai_akhir = (tugas * 0.3) + (uts * 0.3) + (uas * 0.4)

# Tentukan grade dan status
if nilai_akhir >= 80:
    grade = "A"
    status = "Lulus dengan pujian"
elif nilai_akhir >= 70:
    grade = "B"
    status = "Lulus"
elif nilai_akhir >= 60:
    grade = "C"
    status = "Lulus"
elif nilai_akhir >= 50:
    grade = "D"
    status = "Lulus bersyarat"
else:
    grade = "E"
    status = "Tidak lulus"

print(f"Nilai akhir: {nilai_akhir:.2f}")
print(f"Grade: {grade}")
print(f"Status: {status}")
```

### Kasus 2: Kalkulator Sederhana
```python
# Input dari user
angka1 = float(input("Masukkan angka pertama: "))
operator = input("Masukkan operator (+, -, *, /): ")
angka2 = float(input("Masukkan angka kedua: "))

# Proses perhitungan
if operator == "+":
    hasil = angka1 + angka2
elif operator == "-":
    hasil = angka1 - angka2
elif operator == "*":
    hasil = angka1 * angka2
elif operator == "/":
    if angka2 != 0:
        hasil = angka1 / angka2
    else:
        print("Error: Pembagian dengan nol tidak diperbolehkan")
        hasil = None
else:
    print("Error: Operator tidak valid")
    hasil = None

if hasil is not None:
    print(f"Hasil: {angka1} {operator} {angka2} = {hasil}")
```

## Tips dan Best Practices

1. **Gunakan indentasi yang konsisten**: Python menggunakan indentasi untuk menentukan blok kode.

2. **Buat kondisi yang jelas dan mudah dipahami**: Hindari kondisi yang terlalu kompleks dalam satu baris.

3. **Gunakan operator logika dengan bijak**: Jangan membuat kondisi yang terlalu panjang dan sulit dibaca.

4. **Pertimbangkan urutan kondisi**: Letakkan kondisi yang paling mungkin terjadi di awal untuk efisiensi.

5. **Gunakan komentar**: Berikan komentar pada logika yang kompleks.

## Latihan

1. Buatlah program untuk menentukan apakah suatu tahun adalah tahun kabisat.
2. Buatlah program untuk menentukan jenis segitiga (sama sisi, sama kaki, atau sembarang) berdasarkan panjang ketiga sisinya.
3. Buatlah program untuk menentukan kategori BMI (Body Mass Index) seseorang.
4. Buatlah program untuk menentukan tarif listrik berdasarkan penggunaan kWh.

## Ringkasan

Percabangan adalah struktur kontrol yang memungkinkan program membuat keputusan. Python menyediakan statement if, if-else, dan if-elif-else untuk implementasi percabangan. Operator perbandingan dan logika digunakan untuk membuat kondisi yang kompleks. Percabangan bersarang memungkinkan logika yang lebih rumit dengan menempatkan percabangan di dalam percabangan lain.

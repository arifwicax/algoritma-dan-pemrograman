# Week 6 - Perulangan (Loops)

## Tujuan Pembelajaran
Setelah mempelajari materi ini, mahasiswa diharapkan dapat:
1. Memahami konsep perulangan dalam pemrograman
2. Menggunakan for loop untuk iterasi
3. Menggunakan while loop untuk kondisi berulang
4. Menerapkan fungsi range() dalam perulangan
5. Menggunakan nested loops untuk struktur data kompleks
6. Mengelola flow control dalam loops

## Pendahuluan

Perulangan (loops) adalah struktur kontrol yang memungkinkan eksekusi blok kode secara berulang sampai kondisi tertentu terpenuhi. Perulangan sangat penting dalam pemrograman karena memungkinkan kita untuk mengotomatisasi tugas-tugas yang repetitif dan memproses data dalam jumlah besar secara efisien.

## Jenis-jenis Perulangan di Python

Python menyediakan dua jenis perulangan utama:
1. **for loop** - untuk iterasi melalui sequence (list, tuple, string, range, dll.)
2. **while loop** - untuk perulangan berdasarkan kondisi

## For Loop

### 1. Sintaks Dasar

```python
for variable in sequence:
    # blok kode yang diulang
```

### 2. Iterasi melalui List

```python
# Contoh iterasi melalui list
buah = ["apel", "mangga", "jeruk", "pisang"]

for nama_buah in buah:
    print(f"Saya suka {nama_buah}")
```

Output:
```
Saya suka apel
Saya suka mangga
Saya suka jeruk
Saya suka pisang
```

### 3. Iterasi melalui String

```python
# Iterasi karakter dalam string
kata = "Python"

for karakter in kata:
    print(karakter)
```

Output:
```
P
y
t
h
o
n
```

### 4. Iterasi dengan Index menggunakan enumerate()

```python
# Mendapatkan index dan value
mahasiswa = ["Alice", "Bob", "Charlie"]

for index, nama in enumerate(mahasiswa):
    print(f"{index + 1}. {nama}")
```

Output:
```
1. Alice
2. Bob
3. Charlie
```

## Fungsi range()

Fungsi `range()` adalah salah satu tools paling penting untuk for loop di Python.

### 1. range(stop)

```python
# range(n) menghasilkan angka dari 0 sampai n-1
for i in range(5):
    print(i)
```

Output:
```
0
1
2
3
4
```

### 2. range(start, stop)

```python
# range(start, stop) menghasilkan angka dari start sampai stop-1
for i in range(2, 8):
    print(i)
```

Output:
```
2
3
4
5
6
7
```

### 3. range(start, stop, step)

```python
# range(start, stop, step) dengan langkah tertentu
print("Bilangan genap dari 0 sampai 10:")
for i in range(0, 11, 2):
    print(i)

print("\nHitung mundur:")
for i in range(10, 0, -1):
    print(i)
```

Output:
```
Bilangan genap dari 0 sampai 10:
0
2
4
6
8
10

Hitung mundur:
10
9
8
7
6
5
4
3
2
1
```

## While Loop

### 1. Sintaks Dasar

```python
while kondisi:
    # blok kode yang diulang selama kondisi True
```

### 2. Contoh While Loop Sederhana

```python
# Hitung dari 1 sampai 5
counter = 1

while counter <= 5:
    print(f"Counter: {counter}")
    counter += 1  # Increment counter
```

Output:
```
Counter: 1
Counter: 2
Counter: 3
Counter: 4
Counter: 5
```

### 3. Input Validation dengan While Loop

```python
# Validasi input user
while True:
    try:
        umur = int(input("Masukkan umur Anda: "))
        if umur > 0 and umur < 150:
            break
        else:
            print("Umur harus antara 1-149 tahun")
    except ValueError:
        print("Masukkan angka yang valid!")

print(f"Umur Anda adalah {umur} tahun")
```

## Nested Loops (Perulangan Bersarang)

Nested loops adalah perulangan di dalam perulangan, berguna untuk memproses struktur data 2D atau lebih.

### 1. Contoh Nested For Loop

```python
# Membuat pola bintang
for i in range(5):
    for j in range(i + 1):
        print("*", end="")
    print()  # Pindah ke baris baru
```

Output:
```
*
**
***
****
*****
```

### 2. Iterasi melalui Matriks

```python
# Matriks 3x3
matriks = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Elemen matriks:")
for i in range(len(matriks)):
    for j in range(len(matriks[i])):
        print(f"matriks[{i}][{j}] = {matriks[i][j]}")
```

### 3. Tabel Perkalian

```python
# Membuat tabel perkalian
print("Tabel Perkalian 1-10:")
print("   ", end="")
for i in range(1, 11):
    print(f"{i:4}", end="")
print()

for i in range(1, 11):
    print(f"{i:2}:", end="")
    for j in range(1, 11):
        print(f"{i*j:4}", end="")
    print()
```

## Loop Control Statements

### 1. break Statement

`break` digunakan untuk keluar dari loop secara prematur.

```python
# Mencari angka dalam list
angka = [1, 3, 5, 7, 9, 11, 13]
target = 7

for i, num in enumerate(angka):
    if num == target:
        print(f"Angka {target} ditemukan pada index {i}")
        break
else:
    print(f"Angka {target} tidak ditemukan")
```

### 2. continue Statement

`continue` digunakan untuk skip iterasi saat ini dan lanjut ke iterasi berikutnya.

```python
# Skip bilangan genap, hanya print bilangan ganjil
for i in range(1, 11):
    if i % 2 == 0:
        continue  # Skip bilangan genap
    print(f"Bilangan ganjil: {i}")
```

Output:
```
Bilangan ganjil: 1
Bilangan ganjil: 3
Bilangan ganjil: 5
Bilangan ganjil: 7
Bilangan ganjil: 9
```

### 3. else Clause dalam Loop

Loop di Python dapat memiliki clause `else` yang dieksekusi jika loop selesai normal (tidak di-break).

```python
# Cek apakah semua angka positif
angka = [2, 4, 6, 8, 10]

for num in angka:
    if num < 0:
        print("Ditemukan angka negatif!")
        break
else:
    print("Semua angka positif!")
```

## Contoh Penerapan Perulangan

### 1. Menghitung Faktorial

```python
def hitung_faktorial(n):
    """Menghitung faktorial menggunakan for loop"""
    faktorial = 1
    
    for i in range(1, n + 1):
        faktorial *= i
    
    return faktorial

# Test
angka = 5
result = hitung_faktorial(angka)
print(f"{angka}! = {result}")
```

### 2. Deret Fibonacci

```python
def fibonacci(n):
    """Generate deret fibonacci sebanyak n bilangan"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib = [0, 1]
    for i in range(2, n):
        next_fib = fib[i-1] + fib[i-2]
        fib.append(next_fib)
    
    return fib

# Test
print("Deret Fibonacci 10 bilangan pertama:")
fib_sequence = fibonacci(10)
for i, nilai in enumerate(fib_sequence):
    print(f"F({i}) = {nilai}")
```

### 3. Validasi Input dengan While Loop

```python
def input_integer(prompt, min_val=None, max_val=None):
    """Input integer dengan validasi"""
    while True:
        try:
            value = int(input(prompt))
            
            if min_val is not None and value < min_val:
                print(f"Nilai harus minimal {min_val}")
                continue
            
            if max_val is not None and value > max_val:
                print(f"Nilai harus maksimal {max_val}")
                continue
            
            return value
        
        except ValueError:
            print("Masukkan angka yang valid!")

# Penggunaan
# umur = input_integer("Masukkan umur (1-120): ", 1, 120)
# print(f"Umur Anda: {umur}")
```

### 4. Pencarian dalam List

```python
def cari_linear(data, target):
    """Linear search dengan for loop"""
    for i, item in enumerate(data):
        if item == target:
            return i
    return -1

def cari_all_occurrences(data, target):
    """Cari semua kemunculan target"""
    indices = []
    for i, item in enumerate(data):
        if item == target:
            indices.append(i)
    return indices

# Test
data = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
target = 5

print(f"Data: {data}")
print(f"Mencari: {target}")

index = cari_linear(data, target)
if index != -1:
    print(f"Ditemukan pada index: {index}")
else:
    print("Tidak ditemukan")

all_indices = cari_all_occurrences(data, target)
print(f"Semua kemunculan pada index: {all_indices}")
```

## Optimasi dan Best Practices

### 1. List Comprehension sebagai Alternatif Loop

```python
# Menggunakan for loop biasa
squares_loop = []
for i in range(1, 11):
    squares_loop.append(i ** 2)

# Menggunakan list comprehension (lebih pythonic)
squares_comp = [i ** 2 for i in range(1, 11)]

print(f"Loop biasa: {squares_loop}")
print(f"List comprehension: {squares_comp}")
```

### 2. Menggunakan Built-in Functions

```python
# Menghitung total dengan loop
numbers = [1, 2, 3, 4, 5]

total_loop = 0
for num in numbers:
    total_loop += num

# Menggunakan built-in function (lebih efisien)
total_builtin = sum(numbers)

print(f"Total dengan loop: {total_loop}")
print(f"Total dengan sum(): {total_builtin}")
```

### 3. Enumerate vs Manual Counter

```python
items = ["a", "b", "c", "d"]

# Manual counter (tidak disarankan)
counter = 0
for item in items:
    print(f"{counter}: {item}")
    counter += 1

print()

# Menggunakan enumerate (disarankan)
for i, item in enumerate(items):
    print(f"{i}: {item}")
```

## Debugging dan Common Mistakes

### 1. Infinite Loop

```python
# SALAH - infinite loop
# counter = 1
# while counter <= 5:
#     print(counter)
#     # Lupa increment counter!

# BENAR
counter = 1
while counter <= 5:
    print(counter)
    counter += 1  # Jangan lupa increment!
```

### 2. Off-by-One Errors

```python
# Hati-hati dengan batas loop
data = [1, 2, 3, 4, 5]

# SALAH - IndexError karena len(data) = 5, tapi index terakhir = 4
# for i in range(len(data) + 1):
#     print(data[i])

# BENAR
for i in range(len(data)):
    print(data[i])

# ATAU lebih baik lagi
for item in data:
    print(item)
```

### 3. Modifying List While Iterating

```python
# SALAH - mengubah list saat iterasi
data = [1, 2, 3, 4, 5]
# for item in data:
#     if item % 2 == 0:
#         data.remove(item)  # Berbahaya!

# BENAR - iterasi mundur atau buat list baru
data = [1, 2, 3, 4, 5]
for i in range(len(data) - 1, -1, -1):
    if data[i] % 2 == 0:
        data.pop(i)

print(data)  # [1, 3, 5]
```

## Perbandingan For vs While

### Kapan Menggunakan For Loop:
- Ketika tahu berapa kali iterasi yang dibutuhkan
- Ketika iterasi melalui sequence (list, string, range)
- Untuk counting loop

### Kapan Menggunakan While Loop:
- Ketika kondisi berhenti tidak diketahui pasti
- Untuk input validation
- Untuk event-driven loops

## Latihan dan Contoh Soal

### 1. Menghitung Rata-rata

```python
def hitung_rata_rata(nilai_list):
    """Hitung rata-rata dari list nilai"""
    if not nilai_list:
        return 0
    
    total = 0
    for nilai in nilai_list:
        total += nilai
    
    return total / len(nilai_list)

# Test
nilai_mahasiswa = [80, 75, 90, 85, 88]
rata_rata = hitung_rata_rata(nilai_mahasiswa)
print(f"Nilai: {nilai_mahasiswa}")
print(f"Rata-rata: {rata_rata:.2f}")
```

### 2. Palindrome Checker

```python
def is_palindrome(text):
    """Cek apakah text adalah palindrome"""
    # Convert ke lowercase dan remove spaces
    text = text.lower().replace(" ", "")
    
    # Cek dengan loop
    for i in range(len(text) // 2):
        if text[i] != text[len(text) - 1 - i]:
            return False
    
    return True

# Test
test_words = ["madam", "racecar", "hello", "A man a plan a canal Panama"]

for word in test_words:
    result = is_palindrome(word)
    print(f"'{word}' adalah palindrome: {result}")
```

### 3. Pattern Printing

```python
def print_triangle_pattern(n):
    """Print berbagai pattern segitiga"""
    
    print(f"1. Right Triangle (n={n}):")
    for i in range(1, n + 1):
        for j in range(i):
            print("*", end="")
        print()
    
    print(f"\n2. Inverted Triangle (n={n}):")
    for i in range(n, 0, -1):
        for j in range(i):
            print("*", end="")
        print()
    
    print(f"\n3. Centered Triangle (n={n}):")
    for i in range(1, n + 1):
        # Print spaces
        for j in range(n - i):
            print(" ", end="")
        # Print stars
        for j in range(2 * i - 1):
            print("*", end="")
        print()

# Test pattern
print_triangle_pattern(5)
```

## Ringkasan

Perulangan adalah konsep fundamental dalam pemrograman yang memungkinkan:

1. **For Loop** - Iterasi melalui sequence dengan jumlah yang sudah diketahui
2. **While Loop** - Iterasi berdasarkan kondisi yang dinamis
3. **Range Function** - Generate sequence angka untuk for loop
4. **Nested Loops** - Perulangan bersarang untuk struktur data kompleks
5. **Loop Control** - break, continue, dan else untuk mengontrol alur perulangan

### Tips Penting:
- Selalu pastikan ada kondisi untuk menghentikan loop (avoid infinite loop)
- Gunakan for loop untuk sequence, while loop untuk kondisi
- Leverage built-in functions dan list comprehension untuk kode yang lebih efisien
- Hati-hati dengan off-by-one errors dan modifikasi data saat iterasi

Perulangan membuat program lebih powerful dan efisien dalam menangani data dan tugas repetitif.

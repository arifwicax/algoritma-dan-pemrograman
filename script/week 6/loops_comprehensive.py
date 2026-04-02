# Praktikum Week 6 - Perulangan (Loops)
# Comprehensive examples of loops in Python

print("=" * 60)
print("    PRAKTIKUM PERULANGAN (LOOPS)")
print("=" * 60)

# ===== BAGIAN 1: FOR LOOP DASAR =====
print("\n1. FOR LOOP DASAR")
print("-" * 30)

print("a) Iterasi melalui List:")
buah = ["apel", "mangga", "jeruk", "pisang", "anggur"]
for i, nama_buah in enumerate(buah):
    print(f"   {i+1}. {nama_buah.title()}")

print("\nb) Iterasi melalui String:")
kata = "PYTHON"
print(f"   Kata: {kata}")
print("   Karakter:", end=" ")
for karakter in kata:
    print(karakter, end="-" if karakter != kata[-1] else "")
print()

print("\nc) Iterasi dengan Dictionary:")
mahasiswa = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "Diana": 96
}

print("   Nilai Mahasiswa:")
for nama, nilai in mahasiswa.items():
    status = "LULUS" if nilai >= 80 else "TIDAK LULUS"
    print(f"   {nama:10}: {nilai:3} -> {status}")

print("\n" + "=" * 60)

# ===== BAGIAN 2: RANGE FUNCTION =====
print("\n2. FUNGSI RANGE()")
print("-" * 30)

print("a) range(stop):")
print("   ", end="")
for i in range(7):
    print(i, end=" ")
print()

print("\nb) range(start, stop):")
print("   ", end="")
for i in range(3, 10):
    print(i, end=" ")
print()

print("\nc) range(start, stop, step):")
print("   Bilangan genap 0-20:", end=" ")
for i in range(0, 21, 2):
    print(i, end=" ")

print("\n   Hitung mundur 10-1:", end=" ")
for i in range(10, 0, -1):
    print(i, end=" ")
print()

print("\nd) Praktis - Tabel Kuadrat:")
print("   n  | n²  | n³")
print("   ---|-----|-----")
for i in range(1, 6):
    print(f"   {i:2} | {i**2:2}  | {i**3:3}")

print("\n" + "=" * 60)

# ===== BAGIAN 3: WHILE LOOP =====
print("\n3. WHILE LOOP")
print("-" * 30)

print("a) Counter sederhana:")
counter = 1
print("   ", end="")
while counter <= 5:
    print(f"[{counter}]", end=" ")
    counter += 1
print()

print("\nb) Input validation (simulasi):")
print("   Simulasi input angka 1-10:")

# Simulasi beberapa input (dalam praktik nyata gunakan input())
simulated_inputs = ["abc", "-5", "15", "7"]
input_index = 0

while True:
    # Simulasi input
    if input_index < len(simulated_inputs):
        user_input = simulated_inputs[input_index]
        print(f"   Input: '{user_input}'")
        input_index += 1
    else:
        break  # Untuk demo, keluar setelah semua input dicoba
    
    try:
        angka = int(user_input)
        if 1 <= angka <= 10:
            print(f"   ✅ Valid: {angka}")
            break
        else:
            print("   ❌ Angka harus antara 1-10")
    except ValueError:
        print("   ❌ Input harus berupa angka")

print("\nc) Hitung digit angka:")
number = 12345
original = number
digit_count = 0

print(f"   Angka: {original}")
while number > 0:
    digit = number % 10
    print(f"   Digit: {digit}")
    number //= 10
    digit_count += 1

print(f"   Total digit: {digit_count}")

print("\n" + "=" * 60)

# ===== BAGIAN 4: NESTED LOOPS =====
print("\n4. NESTED LOOPS (PERULANGAN BERSARANG)")
print("-" * 30)

print("a) Pattern Bintang:")
rows = 5
for i in range(1, rows + 1):
    print("   ", end="")
    for j in range(i):
        print("*", end="")
    print(f"  <- Baris {i}")

print("\nb) Pattern Angka:")
for i in range(1, 5):
    print("   ", end="")
    for j in range(1, i + 1):
        print(j, end="")
    print()

print("\nc) Tabel Perkalian Mini (1-5):")
print("     ", end="")
for j in range(1, 6):
    print(f"{j:3}", end="")
print()

print("   " + "-" * 18)

for i in range(1, 6):
    print(f"   {i}|", end="")
    for j in range(1, 6):
        hasil = i * j
        print(f"{hasil:3}", end="")
    print()

print("\nd) Matriks 3x3:")
matriks = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("   Matriks:")
for i in range(len(matriks)):
    print("   ", end="")
    for j in range(len(matriks[i])):
        print(f"{matriks[i][j]:3}", end="")
    print()

print("   Akses elemen:")
for i in range(len(matriks)):
    for j in range(len(matriks[i])):
        print(f"   matriks[{i}][{j}] = {matriks[i][j]}")

print("\n" + "=" * 60)

# ===== BAGIAN 5: LOOP CONTROL (BREAK & CONTINUE) =====
print("\n5. LOOP CONTROL (BREAK & CONTINUE)")
print("-" * 30)

print("a) BREAK - Cari angka dalam list:")
angka_list = [2, 4, 6, 7, 8, 10, 12]
target = 7

print(f"   List: {angka_list}")
print(f"   Mencari: {target}")

for i, num in enumerate(angka_list):
    print(f"   Checking index {i}: {num}")
    if num == target:
        print(f"   ✅ Ditemukan {target} pada index {i}")
        break
else:
    print(f"   ❌ {target} tidak ditemukan")

print("\nb) CONTINUE - Skip bilangan genap:")
print("   Bilangan ganjil 1-10:")
for i in range(1, 11):
    if i % 2 == 0:
        continue  # Skip bilangan genap
    print(f"   {i} (ganjil)")

print("\nc) ELSE dalam Loop:")
print("   Cek apakah semua angka positif:")
test_numbers = [2, 4, 6, 8, 10]

for num in test_numbers:
    print(f"   Checking {num}...")
    if num < 0:
        print("   ❌ Ditemukan angka negatif!")
        break
else:
    print("   ✅ Semua angka positif!")

print("\n" + "=" * 60)

# ===== BAGIAN 6: ALGORITMA DENGAN LOOPS =====
print("\n6. ALGORITMA DENGAN LOOPS")
print("-" * 30)

print("a) Faktorial:")
def hitung_faktorial(n):
    faktorial = 1
    for i in range(1, n + 1):
        faktorial *= i
    return faktorial

for num in [3, 5, 7]:
    result = hitung_faktorial(num)
    print(f"   {num}! = {result}")

print("\nb) Deret Fibonacci:")
def fibonacci_sequence(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    fib = [0, 1]
    for i in range(2, n):
        next_fib = fib[i-1] + fib[i-2]
        fib.append(next_fib)
    
    return fib

fib_10 = fibonacci_sequence(10)
print(f"   Fibonacci (10 bilangan): {fib_10}")

print("\nc) Bilangan Prima:")
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print("   Bilangan prima 1-20:")
primes = []
for i in range(1, 21):
    if is_prime(i):
        primes.append(i)

print(f"   {primes}")

print("\nd) Pencarian Linear:")
def linear_search(data, target):
    for i, item in enumerate(data):
        if item == target:
            return i
    return -1

search_data = [3, 7, 1, 9, 4, 6, 8, 2]
search_target = 9

index = linear_search(search_data, search_target)
print(f"   Data: {search_data}")
print(f"   Cari: {search_target}")
if index != -1:
    print(f"   ✅ Ditemukan pada index {index}")
else:
    print(f"   ❌ Tidak ditemukan")

print("\n" + "=" * 60)

# ===== BAGIAN 7: LIST COMPREHENSION =====
print("\n7. LIST COMPREHENSION (ALTERNATIVE LOOP)")
print("-" * 30)

print("a) Squares dengan loop biasa vs comprehension:")
# Loop biasa
squares_loop = []
for i in range(1, 6):
    squares_loop.append(i**2)

# List comprehension
squares_comp = [i**2 for i in range(1, 6)]

print(f"   Loop biasa: {squares_loop}")
print(f"   Comprehension: {squares_comp}")

print("\nb) Filter dengan kondisi:")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Bilangan genap
evens = [x for x in numbers if x % 2 == 0]
print(f"   Bilangan genap: {evens}")

# Kuadrat bilangan ganjil
odd_squares = [x**2 for x in numbers if x % 2 == 1]
print(f"   Kuadrat ganjil: {odd_squares}")

print("\nc) Dictionary comprehension:")
# Buat dictionary angka -> kuadrat
number_squares = {i: i**2 for i in range(1, 6)}
print(f"   Number squares: {number_squares}")

print("\n" + "=" * 60)

# ===== BAGIAN 8: APLIKASI PRAKTIS =====
print("\n8. APLIKASI PRAKTIS")
print("-" * 30)

print("a) Statistik List:")
data_nilai = [85, 90, 78, 92, 88, 76, 94, 82]

total = sum(data_nilai)
count = len(data_nilai)
mean = total / count

# Cari min dan max dengan loop
minimum = data_nilai[0]
maximum = data_nilai[0]

for nilai in data_nilai:
    if nilai < minimum:
        minimum = nilai
    if nilai > maximum:
        maximum = nilai

print(f"   Data: {data_nilai}")
print(f"   Total: {total}")
print(f"   Count: {count}")
print(f"   Mean: {mean:.2f}")
print(f"   Min: {minimum}")
print(f"   Max: {maximum}")

print("\nb) Word Count:")
text = "python programming is fun and python is powerful"
words = text.split()

word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(f"   Text: '{text}'")
print("   Word count:")
for word, count in word_count.items():
    print(f"     '{word}': {count}")

print("\nc) Validasi Password:")
def validate_password(password):
    criteria = {
        "length": len(password) >= 8,
        "uppercase": False,
        "lowercase": False,
        "digit": False
    }
    
    for char in password:
        if char.isupper():
            criteria["uppercase"] = True
        elif char.islower():
            criteria["lowercase"] = True
        elif char.isdigit():
            criteria["digit"] = True
    
    return criteria

test_passwords = ["hello", "Hello123", "PASSWORD", "MyPass123"]

print("   Password validation:")
for pwd in test_passwords:
    result = validate_password(pwd)
    valid = all(result.values())
    status = "✅ VALID" if valid else "❌ INVALID"
    print(f"     '{pwd}' -> {status}")
    if not valid:
        missing = [k for k, v in result.items() if not v]
        print(f"       Missing: {', '.join(missing)}")

print("\n" + "=" * 60)

# ===== BAGIAN 9: PERFORMANCE TIPS =====
print("\n9. PERFORMANCE TIPS")
print("-" * 30)

import time

print("a) Built-in functions vs manual loops:")

large_list = list(range(1000))

# Manual sum dengan loop
start_time = time.time()
manual_sum = 0
for num in large_list:
    manual_sum += num
manual_time = time.time() - start_time

# Built-in sum
start_time = time.time()
builtin_sum = sum(large_list)
builtin_time = time.time() - start_time

print(f"   Manual sum: {manual_sum} (Time: {manual_time:.6f}s)")
print(f"   Built-in sum: {builtin_sum} (Time: {builtin_time:.6f}s)")
print(f"   Built-in is {manual_time/builtin_time:.1f}x faster")

print("\nb) List comprehension vs append loop:")

# Append loop
start_time = time.time()
squares_append = []
for i in range(1000):
    squares_append.append(i**2)
append_time = time.time() - start_time

# List comprehension
start_time = time.time()
squares_comp = [i**2 for i in range(1000)]
comp_time = time.time() - start_time

print(f"   Append loop time: {append_time:.6f}s")
print(f"   Comprehension time: {comp_time:.6f}s")
print(f"   Comprehension is {append_time/comp_time:.1f}x faster")

print("\n" + "=" * 60)

# ===== BAGIAN 10: DEBUGGING TIPS =====
print("\n10. DEBUGGING TIPS")
print("-" * 30)

print("a) Menghindari Infinite Loop:")
print("   SALAH: while True tanpa break condition")
print("   BENAR: selalu ada kondisi untuk keluar")

print("\nb) Off-by-One Error:")
data = [1, 2, 3, 4, 5]
print(f"   List: {data}")
print(f"   Length: {len(data)}")
print(f"   Valid indexes: 0 to {len(data)-1}")
print("   SALAH: for i in range(len(data)+1)")  # Will cause IndexError
print("   BENAR: for i in range(len(data))")

print("\nc) Modifying list while iterating:")
original = [1, 2, 3, 4, 5, 6]
to_remove = [2, 4, 6]

print(f"   Original: {original}")
print(f"   To remove: {to_remove}")

# BENAR: iterate backwards
safe_copy = original.copy()
for i in range(len(safe_copy) - 1, -1, -1):
    if safe_copy[i] in to_remove:
        safe_copy.pop(i)

print(f"   After removal: {safe_copy}")

print("\n" + "=" * 60)
print("    PRAKTIKUM SELESAI")
print("    Anda telah mempelajari semua aspek perulangan!")
print("=" * 60)
# Praktikum Week 4 - Percabangan
# Contoh-contoh implementasi percabangan dalam Python

# ===== CONTOH 1: IF SEDERHANA =====
print("=== CONTOH 1: IF SEDERHANA ===")
umur = int(input("Masukkan umur Anda: "))

if umur >= 17:
    print("Anda sudah dapat mengurus SIM")
    
if umur >= 18:
    print("Anda sudah dapat memilih dalam Pemilu")

print()

# ===== CONTOH 2: IF-ELSE =====
print("=== CONTOH 2: IF-ELSE ===")
password = input("Masukkan password: ")

if password == "rahasia123":
    print("Login berhasil!")
else:
    print("Password salah!")

print()

# ===== CONTOH 3: IF-ELIF-ELSE =====
print("=== CONTOH 3: SISTEM PENILAIAN ===")
nilai = float(input("Masukkan nilai (0-100): "))

if nilai >= 90:
    grade = "A"
    keterangan = "Luar biasa!"
elif nilai >= 80:
    grade = "B"
    keterangan = "Sangat baik"
elif nilai >= 70:
    grade = "C"
    keterangan = "Baik"
elif nilai >= 60:
    grade = "D"
    keterangan = "Cukup"
else:
    grade = "E"
    keterangan = "Perlu perbaikan"

print(f"Grade: {grade}")
print(f"Keterangan: {keterangan}")

print()

# ===== CONTOH 4: OPERATOR LOGIKA AND =====
print("=== CONTOH 4: PENGAJUAN KREDIT ===")
umur = int(input("Masukkan umur: "))
gaji = int(input("Masukkan gaji bulanan: "))

if umur >= 21 and gaji >= 3000000:
    print("Pengajuan kredit disetujui")
else:
    print("Pengajuan kredit ditolak")
    if umur < 21:
        print("Alasan: Umur belum memenuhi syarat (minimal 21 tahun)")
    if gaji < 3000000:
        print("Alasan: Gaji belum memenuhi syarat (minimal Rp 3.000.000)")

print()

# ===== CONTOH 5: OPERATOR LOGIKA OR =====
print("=== CONTOH 5: CEK HARI LIBUR ===")
hari = input("Masukkan hari: ").lower()

if hari == "sabtu" or hari == "minggu":
    print("Hari ini adalah hari libur!")
else:
    print("Hari ini adalah hari kerja")

print()

# ===== CONTOH 6: OPERATOR LOGIKA NOT =====
print("=== CONTOH 6: CEK CUACA ===")
hujan = input("Apakah sedang hujan? (ya/tidak): ").lower()

if not (hujan == "ya"):
    print("Cuaca cerah, cocok untuk aktivitas outdoor!")
else:
    print("Sebaiknya di dalam ruangan saja")

print()

# ===== CONTOH 7: PERCABANGAN BERSARANG ===
print("=== CONTOH 7: REKOMENDASI AKTIVITAS ===")
cuaca = input("Bagaimana cuacanya? (cerah/berawan/hujan): ").lower()
suhu = int(input("Berapa suhu saat ini? (Celsius): "))

if cuaca == "cerah":
    if suhu > 25:
        print("Cuaca panas dan cerah - cocok untuk berenang!")
    elif suhu > 20:
        print("Cuaca hangat dan cerah - cocok untuk piknik!")
    else:
        print("Cerah tapi dingin - cocok untuk jalan santai")
elif cuaca == "berawan":
    if suhu > 20:
        print("Cuaca berawan hangat - cocok untuk olahraga ringan")
    else:
        print("Cuaca berawan dingin - cocok untuk membaca di kafe")
else:
    print("Cuaca hujan - sebaiknya di rumah saja")

print()

# ===== CONTOH 8: VALIDASI INPUT =====
print("=== CONTOH 8: VALIDASI BILANGAN ===")
try:
    bilangan = float(input("Masukkan sebuah bilangan: "))
    
    if bilangan > 0:
        print(f"{bilangan} adalah bilangan positif")
        if bilangan % 2 == 0:
            print("Dan bilangan tersebut adalah bilangan genap")
        else:
            print("Dan bilangan tersebut adalah bilangan ganjil")
    elif bilangan < 0:
        print(f"{bilangan} adalah bilangan negatif")
    else:
        print("Bilangan yang dimasukkan adalah nol")
        
except ValueError:
    print("Input tidak valid! Harap masukkan bilangan.")

print("\n=== PROGRAM SELESAI ===")
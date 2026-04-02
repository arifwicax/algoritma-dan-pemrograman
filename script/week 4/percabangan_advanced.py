# Program Kalkulator Sederhana dengan Percabangan

def kalkulator():
    """
    Program kalkulator sederhana yang mengimplementasikan percabangan
    untuk menentukan operasi matematika yang akan dilakukan.
    """
    print("=" * 40)
    print("    KALKULATOR SEDERHANA")
    print("=" * 40)
    
    while True:
        try:
            # Input angka pertama
            angka1 = float(input("\nMasukkan angka pertama: "))
            
            # Tampilkan menu operasi
            print("\nPilih operasi:")
            print("1. Penjumlahan (+)")
            print("2. Pengurangan (-)")
            print("3. Perkalian (*)")
            print("4. Pembagian (/)")
            print("5. Pembagian bulat (//)")
            print("6. Modulus (%)")
            print("7. Pangkat (**)")
            print("0. Keluar")
            
            pilihan = input("\nMasukkan pilihan (0-7): ")
            
            # Keluar dari program
            if pilihan == "0":
                print("Terima kasih telah menggunakan kalkulator!")
                break
            
            # Validasi pilihan
            if pilihan not in ["1", "2", "3", "4", "5", "6", "7"]:
                print("Pilihan tidak valid! Silakan pilih angka 0-7.")
                continue
            
            # Input angka kedua
            angka2 = float(input("Masukkan angka kedua: "))
            
            # Proses perhitungan menggunakan percabangan
            if pilihan == "1":
                hasil = angka1 + angka2
                operator = "+"
            elif pilihan == "2":
                hasil = angka1 - angka2
                operator = "-"
            elif pilihan == "3":
                hasil = angka1 * angka2
                operator = "*"
            elif pilihan == "4":
                # Cek pembagian dengan nol
                if angka2 == 0:
                    print("Error: Tidak dapat membagi dengan nol!")
                    continue
                hasil = angka1 / angka2
                operator = "/"
            elif pilihan == "5":
                # Cek pembagian dengan nol
                if angka2 == 0:
                    print("Error: Tidak dapat membagi dengan nol!")
                    continue
                hasil = angka1 // angka2
                operator = "//"
            elif pilihan == "6":
                # Cek modulus dengan nol
                if angka2 == 0:
                    print("Error: Tidak dapat modulus dengan nol!")
                    continue
                hasil = angka1 % angka2
                operator = "%"
            elif pilihan == "7":
                hasil = angka1 ** angka2
                operator = "**"
            
            # Tampilkan hasil
            print(f"\nHasil: {angka1} {operator} {angka2} = {hasil}")
            
            # Analisis hasil (contoh percabangan tambahan)
            if isinstance(hasil, float) and hasil.is_integer():
                hasil = int(hasil)
            
            if pilihan in ["1", "2", "3"] and hasil > 100:
                print("Catatan: Hasil perhitungan cukup besar!")
            elif pilihan == "4" and hasil < 1 and hasil > 0:
                print("Catatan: Hasil pembagian adalah bilangan desimal kecil.")
                
        except ValueError:
            print("Error: Input harus berupa angka!")
        except Exception as e:
            print(f"Error tidak terduga: {e}")

def cek_bilangan():
    """
    Program untuk menganalisis karakteristik suatu bilangan
    menggunakan berbagai kondisi percabangan.
    """
    print("\n" + "=" * 40)
    print("    ANALISIS BILANGAN")
    print("=" * 40)
    
    try:
        bilangan = int(input("Masukkan sebuah bilangan bulat: "))
        
        print(f"\nAnalisis untuk bilangan: {bilangan}")
        print("-" * 30)
        
        # Cek positif, negatif, atau nol
        if bilangan > 0:
            print("✓ Bilangan positif")
        elif bilangan < 0:
            print("✓ Bilangan negatif")
        else:
            print("✓ Bilangan nol")
        
        # Cek genap atau ganjil (hanya untuk bilangan bukan nol)
        if bilangan != 0:
            if bilangan % 2 == 0:
                print("✓ Bilangan genap")
            else:
                print("✓ Bilangan ganjil")
        
        # Cek kelipatan tertentu
        if bilangan % 5 == 0 and bilangan != 0:
            print("✓ Kelipatan 5")
        
        if bilangan % 3 == 0 and bilangan != 0:
            print("✓ Kelipatan 3")
        
        # Cek bilangan prima sederhana (untuk bilangan > 1)
        if bilangan > 1:
            is_prima = True
            for i in range(2, int(bilangan ** 0.5) + 1):
                if bilangan % i == 0:
                    is_prima = False
                    break
            
            if is_prima:
                print("✓ Bilangan prima")
            else:
                print("✓ Bilangan komposit")
        
        # Kategorikan berdasarkan rentang
        if bilangan >= 1000:
            kategori = "ribuan atau lebih"
        elif bilangan >= 100:
            kategori = "ratusan"
        elif bilangan >= 10:
            kategori = "puluhan"
        elif bilangan >= 0:
            kategori = "satuan"
        else:
            kategori = "bilangan negatif"
        
        print(f"✓ Kategori: {kategori}")
        
    except ValueError:
        print("Error: Input harus berupa bilangan bulat!")

def sistem_login():
    """
    Simulasi sistem login dengan percabangan
    untuk validasi username dan password.
    """
    print("\n" + "=" * 40)
    print("    SISTEM LOGIN")
    print("=" * 40)
    
    # Database user sederhana
    users = {
        "admin": "admin123",
        "user1": "password1",
        "user2": "password2",
        "mahasiswa": "kampus2024"
    }
    
    max_attempts = 3
    attempts = 0
    
    while attempts < max_attempts:
        username = input(f"\nPercobaan {attempts + 1}/{max_attempts}")
        username = input("Username: ")
        password = input("Password: ")
        
        # Cek apakah username ada
        if username not in users:
            print("❌ Username tidak ditemukan!")
        elif users[username] != password:
            print("❌ Password salah!")
        else:
            print("✅ Login berhasil!")
            # Tentukan hak akses berdasarkan username
            if username == "admin":
                print("🔧 Anda login sebagai Administrator")
                print("   Akses: Semua fitur tersedia")
            elif username.startswith("user"):
                print("👤 Anda login sebagai User")
                print("   Akses: Fitur terbatas")
            else:
                print("🎓 Anda login sebagai Mahasiswa")
                print("   Akses: Fitur akademik")
            return True
        
        attempts += 1
        
        if attempts < max_attempts:
            print(f"Sisa percobaan: {max_attempts - attempts}")
    
    print("\n❌ Batas percobaan login habis!")
    print("   Akun diblokir sementara.")
    return False

def menu_utama():
    """
    Menu utama program yang mengintegrasikan semua fungsi
    dengan menggunakan percabangan untuk navigasi.
    """
    while True:
        print("\n" + "=" * 50)
        print("    PROGRAM DEMONSTRASI PERCABANGAN")
        print("=" * 50)
        print("1. Kalkulator Sederhana")
        print("2. Analisis Bilangan")
        print("3. Simulasi Login")
        print("4. Keluar")
        print("-" * 50)
        
        pilihan = input("Pilih program (1-4): ")
        
        if pilihan == "1":
            kalkulator()
        elif pilihan == "2":
            cek_bilangan()
        elif pilihan == "3":
            sistem_login()
        elif pilihan == "4":
            print("\nTerima kasih telah menggunakan program!")
            print("Sampai jumpa!")
            break
        else:
            print("❌ Pilihan tidak valid! Silakan pilih 1-4.")

# Jalankan program utama
if __name__ == "__main__":
    menu_utama()
# Week 5 - Percabangan Lanjutan (Advanced Branching)

## Tujuan Pembelajaran
Setelah mempelajari materi ini, mahasiswa diharapkan dapat:
1. Menggunakan kondisi kompleks dengan berbagai operator
2. Menerapkan short-circuit evaluation dalam operator logika
3. Menggunakan conditional expression (ternary operator)
4. Mengimplementasikan pattern matching dengan match-case
5. Mengelola error handling dengan try-except
6. Menerapkan best practices dalam percabangan

## Pendahuluan

Percabangan lanjutan meliputi teknik-teknik yang lebih canggih dalam membuat keputusan dalam program. Materi ini akan memperdalam pemahaman tentang kondisi kompleks, optimasi logika, dan struktur percabangan yang lebih efisien.

## Kondisi Kompleks

### 1. Multiple Conditions dengan Operator Logika

Menggabungkan beberapa kondisi dengan operator AND, OR, dan NOT untuk membuat logika yang kompleks.

```python
# Contoh kondisi kompleks
umur = 25
pendidikan = "S1"
pengalaman = 3
gaji_minimum = 5000000

# Kondisi untuk penerimaan karyawan
if (umur >= 22 and umur <= 35) and \
   (pendidikan in ["S1", "S2", "S3"]) and \
   (pengalaman >= 2) and \
   (gaji_minimum <= 6000000):
    print("Kandidat diterima")
else:
    print("Kandidat ditolak")
```

### 2. Operator Membership (in, not in)

```python
# Menggunakan 'in' untuk memeriksa keanggotaan
hari_libur = ["sabtu", "minggu", "senin"]  # senin libur nasional
hari_ini = "sabtu"

if hari_ini in hari_libur:
    print("Hari ini libur!")
else:
    print("Hari ini hari kerja")

# Contoh dengan string
email = "user@gmail.com"
domain_valid = ["gmail.com", "yahoo.com", "outlook.com"]

if email.split("@")[1] in domain_valid:
    print("Email domain valid")
else:
    print("Email domain tidak valid")
```

### 3. Operator Identity (is, is not)

```python
# Menggunakan 'is' untuk membandingkan identitas objek
nilai = None

if nilai is None:
    print("Nilai belum diset")
elif nilai is not None:
    print(f"Nilai: {nilai}")

# Perbedaan antara == dan is
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(list1 == list2)  # True (nilai sama)
print(list1 is list2)  # False (objek berbeda)
print(list1 is list3)  # True (objek sama)
```

## Short-Circuit Evaluation

Python menggunakan short-circuit evaluation pada operator AND dan OR, yang dapat dimanfaatkan untuk optimasi dan pencegahan error.

### 1. Short-Circuit dengan AND

```python
# Jika kondisi pertama False, kondisi kedua tidak dievaluasi
def cek_positif(x):
    print(f"Mengecek apakah {x} positif")
    return x > 0

angka = 0

# Kondisi kedua tidak akan dipanggil jika angka == 0
if angka != 0 and cek_positif(angka):
    print("Angka positif dan tidak nol")
else:
    print("Angka nol atau negatif")
```

### 2. Short-Circuit dengan OR

```python
# Jika kondisi pertama True, kondisi kedua tidak dievaluasi
def default_value():
    print("Menggunakan nilai default")
    return "Default"

user_input = ""

# Jika user_input tidak kosong, default_value() tidak dipanggil
result = user_input or default_value()
print(f"Result: {result}")
```

### 3. Pencegahan Error dengan Short-Circuit

```python
# Mencegah division by zero
def hitung_rata_rata(total, jumlah):
    if jumlah != 0 and total / jumlah > 50:
        return "Rata-rata tinggi"
    else:
        return "Rata-rata rendah atau pembagi nol"

print(hitung_rata_rata(100, 2))  # Rata-rata tinggi
print(hitung_rata_rata(100, 0))  # Rata-rata rendah atau pembagi nol
```

## Conditional Expression (Ternary Operator)

Conditional expression memungkinkan penulisan kondisi dalam satu baris.

### 1. Sintaks Dasar

```python
# Sintaks: nilai_jika_true if kondisi else nilai_jika_false

umur = 17
status = "Dewasa" if umur >= 18 else "Belum Dewasa"
print(status)

# Contoh dengan operasi matematika
a, b = 10, 20
maksimum = a if a > b else b
print(f"Nilai maksimum: {maksimum}")
```

### 2. Nested Ternary

```python
# Ternary bersarang (tidak disarankan untuk logika kompleks)
nilai = 85
grade = "A" if nilai >= 90 else ("B" if nilai >= 80 else "C")
print(f"Grade: {grade}")

# Lebih baik menggunakan if-elif untuk logika kompleks
if nilai >= 90:
    grade = "A"
elif nilai >= 80:
    grade = "B"
else:
    grade = "C"
```

### 3. Penggunaan dalam List/Dictionary

```python
# Dalam list comprehension
angka_list = [1, -2, 3, -4, 5]
absolut_list = [x if x >= 0 else -x for x in angka_list]
print(absolut_list)

# Dalam dictionary
mahasiswa = {"nama": "Budi", "nilai": 85}
status = {
    "nama": mahasiswa["nama"],
    "lulus": "Ya" if mahasiswa["nilai"] >= 70 else "Tidak"
}
print(status)
```

## Pattern Matching dengan Match-Case (Python 3.10+)

Pattern matching adalah fitur baru yang memungkinkan pencocokan pola yang kompleks.

### 1. Basic Match-Case

```python
def proses_nilai(nilai):
    match nilai:
        case 90 | 91 | 92 | 93 | 94 | 95 | 96 | 97 | 98 | 99 | 100:
            return "A"
        case nilai if 80 <= nilai <= 89:
            return "B"
        case nilai if 70 <= nilai <= 79:
            return "C"
        case nilai if 60 <= nilai <= 69:
            return "D"
        case _:  # default case
            return "E"

print(proses_nilai(95))  # A
print(proses_nilai(75))  # C
```

### 2. Pattern Matching dengan Struktur Data

```python
def proses_data(data):
    match data:
        case {"type": "user", "name": str(name), "age": int(age)} if age >= 18:
            return f"User dewasa: {name}"
        case {"type": "user", "name": str(name), "age": int(age)}:
            return f"User anak-anak: {name}"
        case {"type": "admin", "level": level}:
            return f"Admin level {level}"
        case [first, *rest] if len(rest) > 0:
            return f"List dengan elemen pertama {first} dan {len(rest)} lainnya"
        case str(text) if len(text) > 10:
            return "String panjang"
        case _:
            return "Data tidak dikenali"

# Test berbagai data
print(proses_data({"type": "user", "name": "Alice", "age": 25}))
print(proses_data({"type": "admin", "level": 5}))
print(proses_data([1, 2, 3, 4]))
print(proses_data("Hello World!"))
```

## Error Handling dengan Try-Except

Error handling memungkinkan program menangani kesalahan dengan graceful.

### 1. Basic Try-Except

```python
def bagi_aman(a, b):
    try:
        hasil = a / b
        return hasil
    except ZeroDivisionError:
        print("Error: Pembagian dengan nol!")
        return None
    except TypeError:
        print("Error: Input harus berupa angka!")
        return None

print(bagi_aman(10, 2))    # 5.0
print(bagi_aman(10, 0))    # Error: Pembagian dengan nol!
print(bagi_aman(10, "a"))  # Error: Input harus berupa angka!
```

### 2. Multiple Exception Handling

```python
def proses_input(user_input):
    try:
        # Coba konversi ke integer
        angka = int(user_input)
        
        # Coba operasi aritmatika
        hasil = 100 / angka
        
        # Coba akses list
        data = [1, 2, 3, 4, 5]
        return data[angka]
        
    except ValueError:
        return "Error: Input bukan angka valid"
    except ZeroDivisionError:
        return "Error: Tidak bisa membagi dengan nol"
    except IndexError:
        return f"Error: Index {angka} tidak ada dalam list"
    except Exception as e:
        return f"Error tidak terduga: {e}"

# Test berbagai input
print(proses_input("2"))      # 3 (data[2])
print(proses_input("abc"))    # Error: Input bukan angka valid
print(proses_input("0"))      # Error: Tidak bisa membagi dengan nol
print(proses_input("10"))     # Error: Index 10 tidak ada dalam list
```

### 3. Try-Except-Else-Finally

```python
def baca_file(nama_file):
    try:
        with open(nama_file, 'r') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"File {nama_file} tidak ditemukan")
        return None
    except PermissionError:
        print(f"Tidak ada izin untuk membaca {nama_file}")
        return None
    else:
        print("File berhasil dibaca")
        return content
    finally:
        print("Operasi selesai")

# Simulasi
# baca_file("data.txt")
```

## Advanced Conditional Patterns

### 1. Guard Clauses

```python
def proses_pesanan(pesanan):
    # Guard clauses untuk validasi awal
    if not pesanan:
        return "Error: Pesanan kosong"
    
    if "item" not in pesanan:
        return "Error: Tidak ada item dalam pesanan"
    
    if pesanan.get("jumlah", 0) <= 0:
        return "Error: Jumlah harus lebih dari 0"
    
    if not pesanan.get("alamat"):
        return "Error: Alamat diperlukan"
    
    # Logic utama jika semua validasi passed
    total_harga = pesanan["jumlah"] * pesanan.get("harga", 0)
    
    if total_harga > 100000:
        diskon = total_harga * 0.1
        total_harga -= diskon
        return f"Pesanan diproses. Total: Rp{total_harga:,} (dengan diskon)"
    else:
        return f"Pesanan diproses. Total: Rp{total_harga:,}"

# Test
pesanan1 = {"item": "Laptop", "jumlah": 1, "harga": 8000000, "alamat": "Jakarta"}
print(proses_pesanan(pesanan1))
```

### 2. State Machine dengan Dictionary

```python
class MesinATM:
    def __init__(self):
        self.state = "idle"
        self.saldo = 1000000
        self.pin = "1234"
        
        # Dictionary untuk mapping state dan actions
        self.transitions = {
            "idle": {
                "insert_card": "wait_pin",
            },
            "wait_pin": {
                "correct_pin": "menu",
                "wrong_pin": "idle",
            },
            "menu": {
                "check_balance": "show_balance",
                "withdraw": "withdraw_amount",
                "logout": "idle"
            },
            "show_balance": {
                "back": "menu"
            },
            "withdraw_amount": {
                "sufficient_fund": "dispense_cash",
                "insufficient_fund": "menu"
            },
            "dispense_cash": {
                "complete": "menu"
            }
        }
    
    def process_action(self, action, data=None):
        if self.state not in self.transitions:
            return "Error: State tidak valid"
        
        valid_actions = self.transitions[self.state]
        
        if action not in valid_actions:
            return f"Error: Action '{action}' tidak valid pada state '{self.state}'"
        
        # Process specific actions
        if action == "correct_pin":
            if data != self.pin:
                action = "wrong_pin"
        elif action == "withdraw":
            amount = data or 0
            if amount > self.saldo:
                action = "insufficient_fund"
            else:
                action = "sufficient_fund"
                self.saldo -= amount
        
        # Update state
        self.state = valid_actions.get(action, self.state)
        
        return f"Action: {action}, New State: {self.state}"

# Test ATM
atm = MesinATM()
print(atm.process_action("insert_card"))        # wait_pin
print(atm.process_action("correct_pin", "1234")) # menu
print(atm.process_action("check_balance"))       # show_balance
print(atm.process_action("back"))                # menu
print(atm.process_action("withdraw", 500000))    # menu (sufficient fund)
```

## Best Practices untuk Percabangan Lanjutan

### 1. Readability dan Maintainability

```python
# ❌ Kondisi yang sulit dibaca
if user.age >= 18 and user.country == "Indonesia" and user.verified == True and user.account_balance >= 100000 and user.account_type in ["premium", "gold", "platinum"]:
    process_loan()

# ✅ Kondisi yang mudah dibaca
def is_eligible_for_loan(user):
    age_requirement = user.age >= 18
    location_requirement = user.country == "Indonesia"
    verification_requirement = user.verified
    balance_requirement = user.account_balance >= 100000
    account_type_requirement = user.account_type in ["premium", "gold", "platinum"]
    
    return (age_requirement and location_requirement and 
            verification_requirement and balance_requirement and
            account_type_requirement)

if is_eligible_for_loan(user):
    process_loan()
```

### 2. Avoid Deep Nesting

```python
# ❌ Nesting yang terlalu dalam
def process_user_data(user_data):
    if user_data:
        if "profile" in user_data:
            if user_data["profile"]:
                if "preferences" in user_data["profile"]:
                    if user_data["profile"]["preferences"]:
                        return user_data["profile"]["preferences"]
    return {}

# ✅ Menggunakan early returns
def process_user_data(user_data):
    if not user_data:
        return {}
    
    profile = user_data.get("profile")
    if not profile:
        return {}
    
    preferences = profile.get("preferences")
    if not preferences:
        return {}
    
    return preferences
```

### 3. Use Configuration untuk Complex Logic

```python
# ✅ Menggunakan configuration untuk logic yang kompleks
GRADE_CONFIG = {
    'A': {'min': 90, 'max': 100, 'description': 'Excellent'},
    'B': {'min': 80, 'max': 89, 'description': 'Very Good'},
    'C': {'min': 70, 'max': 79, 'description': 'Good'},
    'D': {'min': 60, 'max': 69, 'description': 'Satisfactory'},
    'E': {'min': 0, 'max': 59, 'description': 'Needs Improvement'}
}

def get_grade(score):
    for grade, config in GRADE_CONFIG.items():
        if config['min'] <= score <= config['max']:
            return {
                'grade': grade,
                'description': config['description']
            }
    return {'grade': 'Invalid', 'description': 'Score out of range'}
```

## Contoh Kasus Kompleks

### Sistem Evaluasi Kredit

```python
class CreditEvaluator:
    def __init__(self):
        self.risk_factors = {
            'age': {'min': 21, 'max': 60, 'weight': 0.1},
            'income': {'min': 3000000, 'weight': 0.3},
            'credit_history': {'min': 650, 'weight': 0.4},
            'employment_duration': {'min': 12, 'weight': 0.2}  # months
        }
        
        self.approval_threshold = 0.7
    
    def evaluate_credit(self, applicant):
        try:
            # Validasi input
            required_fields = ['age', 'income', 'credit_score', 'employment_months']
            missing_fields = [field for field in required_fields if field not in applicant]
            
            if missing_fields:
                return {
                    'approved': False,
                    'reason': f"Missing required fields: {', '.join(missing_fields)}"
                }
            
            # Hitung score untuk setiap faktor
            score = 0
            details = {}
            
            # Age factor
            age = applicant['age']
            age_config = self.risk_factors['age']
            if age_config['min'] <= age <= age_config['max']:
                age_score = 1.0
                details['age'] = 'Good'
            else:
                age_score = 0.5 if age > age_config['max'] else 0.0
                details['age'] = 'Risk' if age > age_config['max'] else 'Too Young'
            score += age_score * age_config['weight']
            
            # Income factor
            income = applicant['income']
            income_config = self.risk_factors['income']
            if income >= income_config['min']:
                income_score = min(1.0, income / (income_config['min'] * 2))
                details['income'] = 'Good' if income_score > 0.8 else 'Adequate'
            else:
                income_score = income / income_config['min']
                details['income'] = 'Low'
            score += income_score * income_config['weight']
            
            # Credit history factor
            credit_score = applicant['credit_score']
            credit_config = self.risk_factors['credit_history']
            if credit_score >= credit_config['min']:
                credit_history_score = min(1.0, credit_score / 850)
                details['credit_history'] = 'Excellent' if credit_score >= 750 else 'Good'
            else:
                credit_history_score = credit_score / credit_config['min']
                details['credit_history'] = 'Poor'
            score += credit_history_score * credit_config['weight']
            
            # Employment duration factor
            employment_months = applicant['employment_months']
            employment_config = self.risk_factors['employment_duration']
            if employment_months >= employment_config['min']:
                employment_score = min(1.0, employment_months / 36)  # 3 years ideal
                details['employment'] = 'Stable'
            else:
                employment_score = employment_months / employment_config['min']
                details['employment'] = 'Unstable'
            score += employment_score * employment_config['weight']
            
            # Final decision
            approved = score >= self.approval_threshold
            
            # Determine credit limit if approved
            credit_limit = 0
            interest_rate = 0
            
            if approved:
                # Base limit on income
                credit_limit = min(applicant['income'] * 5, 50000000)  # Max 50M
                
                # Adjust based on score
                if score >= 0.9:
                    credit_limit = int(credit_limit * 1.2)
                    interest_rate = 12.0  # Lower interest for high score
                elif score >= 0.8:
                    interest_rate = 15.0
                else:
                    credit_limit = int(credit_limit * 0.8)
                    interest_rate = 18.0  # Higher interest for lower score
            
            return {
                'approved': approved,
                'score': round(score, 3),
                'details': details,
                'credit_limit': credit_limit,
                'interest_rate': interest_rate,
                'reason': 'Approved' if approved else 'Score below threshold'
            }
            
        except Exception as e:
            return {
                'approved': False,
                'reason': f"Evaluation error: {str(e)}"
            }

# Test sistem evaluasi kredit
evaluator = CreditEvaluator()

applicants = [
    {
        'name': 'Alice',
        'age': 35,
        'income': 8000000,
        'credit_score': 720,
        'employment_months': 24
    },
    {
        'name': 'Bob',
        'age': 22,
        'income': 4000000,
        'credit_score': 680,
        'employment_months': 8
    },
    {
        'name': 'Charlie',
        'age': 45,
        'income': 15000000,
        'credit_score': 780,
        'employment_months': 60
    }
]

print("=== HASIL EVALUASI KREDIT ===")
for applicant in applicants:
    result = evaluator.evaluate_credit(applicant)
    print(f"\nApplicant: {applicant['name']}")
    print(f"Approved: {result['approved']}")
    print(f"Score: {result['score']}")
    print(f"Details: {result['details']}")
    if result['approved']:
        print(f"Credit Limit: Rp{result['credit_limit']:,}")
        print(f"Interest Rate: {result['interest_rate']}%")
    else:
        print(f"Reason: {result['reason']}")
```

## Ringkasan

Percabangan lanjutan meliputi:
1. **Kondisi Kompleks** - Menggabungkan berbagai operator dan kondisi
2. **Short-Circuit Evaluation** - Optimasi dan pencegahan error
3. **Conditional Expression** - Ternary operator untuk kondisi sederhana
4. **Pattern Matching** - Match-case untuk pencocokan pola kompleks
5. **Error Handling** - Try-except untuk menangani kesalahan
6. **Best Practices** - Kode yang readable, maintainable, dan efisien

Teknik-teknik ini memungkinkan penulisan kode yang lebih efisien, robust, dan mudah dipelihara.

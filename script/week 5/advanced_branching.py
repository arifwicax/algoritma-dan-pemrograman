# Praktikum Week 5 - Percabangan Lanjutan
# Advanced Branching Techniques in Python

import random
import json
from typing import Dict, List, Any

print("=" * 60)
print("    PRAKTIKUM PERCABANGAN LANJUTAN")
print("=" * 60)

# ===== DEMONSTRASI 1: KONDISI KOMPLEKS =====
print("\n1. KONDISI KOMPLEKS")
print("-" * 30)

def evaluasi_karyawan(data_karyawan):
    """Evaluasi kelayakan karyawan untuk promosi dengan kondisi kompleks"""
    
    nama = data_karyawan.get("nama", "Unknown")
    umur = data_karyawan.get("umur", 0)
    pengalaman = data_karyawan.get("pengalaman", 0)
    pendidikan = data_karyawan.get("pendidikan", "")
    kinerja = data_karyawan.get("kinerja", 0)
    departemen = data_karyawan.get("departemen", "")
    
    print(f"\nEvaluasi untuk: {nama}")
    print(f"Umur: {umur}, Pengalaman: {pengalaman} tahun")
    print(f"Pendidikan: {pendidikan}, Kinerja: {kinerja}/100")
    print(f"Departemen: {departemen}")
    
    # Kondisi kompleks untuk promosi
    syarat_umur = 25 <= umur <= 50
    syarat_pengalaman = pengalaman >= 2
    syarat_pendidikan = pendidikan.upper() in ["S1", "S2", "S3", "DIPLOMA"]
    syarat_kinerja = kinerja >= 80
    syarat_departemen = departemen.lower() in ["it", "finance", "marketing", "hr"]
    
    # Evaluasi dengan logika kompleks
    if (syarat_umur and syarat_pengalaman and syarat_pendidikan) and \
       (syarat_kinerja and syarat_departemen):
        
        # Tentukan level promosi
        if kinerja >= 95 and pengalaman >= 5:
            level = "Senior Manager"
            bonus = 15000000
        elif kinerja >= 90 and pengalaman >= 3:
            level = "Manager"
            bonus = 10000000
        else:
            level = "Supervisor"
            bonus = 5000000
            
        print(f"✅ PROMOSI DISETUJUI ke {level}")
        print(f"💰 Bonus: Rp{bonus:,}")
        
    else:
        print("❌ PROMOSI DITOLAK")
        alasan = []
        if not syarat_umur:
            alasan.append("Umur tidak sesuai (25-50 tahun)")
        if not syarat_pengalaman:
            alasan.append("Pengalaman kurang (min 2 tahun)")
        if not syarat_pendidikan:
            alasan.append("Pendidikan tidak sesuai")
        if not syarat_kinerja:
            alasan.append("Kinerja kurang (min 80)")
        if not syarat_departemen:
            alasan.append("Departemen tidak eligible")
            
        print("Alasan:")
        for alasan_item in alasan:
            print(f"  - {alasan_item}")

# Test evaluasi karyawan
karyawan_list = [
    {
        "nama": "Alice Johnson",
        "umur": 28,
        "pengalaman": 4,
        "pendidikan": "S1",
        "kinerja": 92,
        "departemen": "IT"
    },
    {
        "nama": "Bob Smith",
        "umur": 35,
        "pengalaman": 6,
        "pendidikan": "S2",
        "kinerja": 96,
        "departemen": "Finance"
    },
    {
        "nama": "Charlie Brown",
        "umur": 24,
        "pengalaman": 1,
        "pendidikan": "S1",
        "kinerja": 75,
        "departemen": "Marketing"
    }
]

for karyawan in karyawan_list:
    evaluasi_karyawan(karyawan)

print("\n" + "=" * 60)

# ===== DEMONSTRASI 2: CONDITIONAL EXPRESSION (TERNARY) =====
print("\n2. CONDITIONAL EXPRESSION")
print("-" * 30)

def demo_ternary():
    """Demonstrasi penggunaan ternary operator"""
    
    print("a) Basic Ternary:")
    for score in [95, 75, 65, 45]:
        grade = "LULUS" if score >= 70 else "TIDAK LULUS"
        print(f"   Score {score}: {grade}")
    
    print("\nb) Ternary dengan Operasi Matematika:")
    numbers = [10, -5, 0, 15, -3]
    absolutes = [x if x >= 0 else -x for x in numbers]
    print(f"   Original: {numbers}")
    print(f"   Absolute: {absolutes}")
    
    print("\nc) Ternary dalam Dictionary:")
    students = [
        {"name": "Alice", "score": 85},
        {"name": "Bob", "score": 65},
        {"name": "Charlie", "score": 92}
    ]
    
    results = [
        {
            "name": student["name"],
            "status": "Pass" if student["score"] >= 70 else "Fail",
            "grade": ("A" if student["score"] >= 90 else
                     "B" if student["score"] >= 80 else
                     "C" if student["score"] >= 70 else "F")
        }
        for student in students
    ]
    
    for result in results:
        print(f"   {result['name']}: {result['status']} ({result['grade']})")

demo_ternary()

print("\n" + "=" * 60)

# ===== DEMONSTRASI 3: SHORT-CIRCUIT EVALUATION =====
print("\n3. SHORT-CIRCUIT EVALUATION")
print("-" * 30)

def expensive_operation(x):
    """Simulasi operasi yang mahal/lambat"""
    print(f"     [Expensive operation called with {x}]")
    return x > 10

def demo_short_circuit():
    """Demonstrasi short-circuit evaluation"""
    
    print("a) Short-circuit dengan AND:")
    test_values = [0, 5, 15]
    
    for val in test_values:
        print(f"   Testing value: {val}")
        # Jika val == 0, expensive_operation tidak dipanggil
        if val != 0 and expensive_operation(val):
            print("     Result: Both conditions true")
        else:
            print("     Result: At least one condition false")
    
    print("\nb) Short-circuit dengan OR:")
    for val in test_values:
        print(f"   Testing value: {val}")
        # Jika val != 0, expensive_operation tidak dipanggil
        if val != 0 or expensive_operation(val):
            print("     Result: At least one condition true")
        else:
            print("     Result: Both conditions false")
    
    print("\nc) Praktis untuk Default Values:")
    user_inputs = ["Alice", "", "Bob", None]
    
    for user_input in user_inputs:
        name = user_input or "Anonymous"
        print(f"   Input: '{user_input}' -> Name: '{name}'")

demo_short_circuit()

print("\n" + "=" * 60)

# ===== DEMONSTRASI 4: ERROR HANDLING =====
print("\n4. ERROR HANDLING")
print("-" * 30)

def safe_calculator():
    """Kalkulator yang aman dengan error handling"""
    
    operations = [
        ("10 / 2", 10, 2, "/"),
        ("10 / 0", 10, 0, "/"),
        ("'10' + 5", "10", 5, "+"),
        ("10 ** 2", 10, 2, "**"),
        ("[1,2,3][5]", [1, 2, 3], 5, "index")
    ]
    
    for desc, a, b, op in operations:
        print(f"\nOperasi: {desc}")
        
        try:
            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                result = a / b
            elif op == "**":
                result = a ** b
            elif op == "index":
                result = a[b]
            else:
                result = "Unknown operation"
            
            print(f"✅ Hasil: {result}")
            
        except ZeroDivisionError:
            print("❌ Error: Tidak bisa membagi dengan nol!")
        except TypeError as e:
            print(f"❌ Error: Type tidak cocok - {e}")
        except IndexError:
            print("❌ Error: Index di luar jangkauan!")
        except Exception as e:
            print(f"❌ Error tidak terduga: {e}")

safe_calculator()

print("\n" + "=" * 60)

# ===== DEMONSTRASI 5: PATTERN MATCHING (Python 3.10+) =====
print("\n5. PATTERN MATCHING DEMO")
print("-" * 30)

def process_data_with_match(data):
    """Demonstrasi pattern matching dengan match-case"""
    
    try:
        match data:
            case int(x) if x > 100:
                return f"Large integer: {x}"
            case int(x) if x > 0:
                return f"Small positive integer: {x}"
            case int(x) if x < 0:
                return f"Negative integer: {x}"
            case 0:
                return "Zero"
            case str(s) if len(s) > 10:
                return f"Long string: '{s[:10]}...'"
            case str(s):
                return f"Short string: '{s}'"
            case [first, *rest] if len(rest) > 2:
                return f"Long list starting with {first}"
            case [single]:
                return f"Single-item list: {single}"
            case {"name": str(name), "age": int(age)} if age >= 18:
                return f"Adult: {name} ({age} years)"
            case {"name": str(name), "age": int(age)}:
                return f"Minor: {name} ({age} years)"
            case _:
                return f"Unknown type: {type(data).__name__}"
    except:
        # Fallback untuk Python < 3.10
        if isinstance(data, int):
            if data > 100:
                return f"Large integer: {data}"
            elif data > 0:
                return f"Small positive integer: {data}"
            elif data < 0:
                return f"Negative integer: {data}"
            else:
                return "Zero"
        elif isinstance(data, str):
            if len(data) > 10:
                return f"Long string: '{data[:10]}...'"
            else:
                return f"Short string: '{data}'"
        elif isinstance(data, list):
            if len(data) > 3:
                return f"Long list starting with {data[0]}"
            elif len(data) == 1:
                return f"Single-item list: {data[0]}"
            else:
                return f"List with {len(data)} items"
        elif isinstance(data, dict):
            if "name" in data and "age" in data:
                age = data["age"]
                name = data["name"]
                if age >= 18:
                    return f"Adult: {name} ({age} years)"
                else:
                    return f"Minor: {name} ({age} years)"
        
        return f"Unknown type: {type(data).__name__}"

# Test pattern matching
test_data = [
    150,
    25,
    -5,
    0,
    "Hello World, this is a long string",
    "Hi",
    [1, 2, 3, 4, 5],
    [42],
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 17},
    {"type": "unknown"}
]

for data in test_data:
    result = process_data_with_match(data)
    print(f"   {str(data)[:30]:30} -> {result}")

print("\n" + "=" * 60)

# ===== DEMONSTRASI 6: STUDI KASUS KOMPLEKS =====
print("\n6. STUDI KASUS: SISTEM PERSETUJUAN PINJAMAN")
print("-" * 30)

class LoanApprovalSystem:
    def __init__(self):
        self.min_credit_score = 650
        self.min_income = 3000000
        self.max_debt_ratio = 0.4
        self.min_employment_months = 12
        
    def evaluate_loan_application(self, application):
        """Evaluasi aplikasi pinjaman dengan logika kompleks"""
        
        try:
            # Validasi input
            required_fields = ["name", "age", "income", "credit_score", 
                             "employment_months", "existing_debt", "loan_amount"]
            
            missing_fields = [field for field in required_fields 
                            if field not in application]
            
            if missing_fields:
                return {
                    "approved": False,
                    "reason": f"Missing fields: {', '.join(missing_fields)}"
                }
            
            # Extract data
            name = application["name"]
            age = application["age"]
            income = application["income"]
            credit_score = application["credit_score"]
            employment_months = application["employment_months"]
            existing_debt = application["existing_debt"]
            loan_amount = application["loan_amount"]
            
            print(f"\nEvaluating application for: {name}")
            print(f"Age: {age}, Income: Rp{income:,}")
            print(f"Credit Score: {credit_score}, Employment: {employment_months} months")
            print(f"Existing Debt: Rp{existing_debt:,}, Requested: Rp{loan_amount:,}")
            
            # Calculate debt-to-income ratio
            new_debt_ratio = (existing_debt + loan_amount * 0.1) / income  # 10% of loan as monthly payment
            
            # Evaluation criteria
            age_ok = 21 <= age <= 65
            income_ok = income >= self.min_income
            credit_ok = credit_score >= self.min_credit_score
            employment_ok = employment_months >= self.min_employment_months
            debt_ratio_ok = new_debt_ratio <= self.max_debt_ratio
            loan_amount_ok = loan_amount <= income * 5  # Max 5x annual income
            
            print(f"\nCriteria Check:")
            print(f"  Age (21-65): {age} -> {'✅' if age_ok else '❌'}")
            print(f"  Income (>={self.min_income:,}): {income:,} -> {'✅' if income_ok else '❌'}")
            print(f"  Credit Score (>={self.min_credit_score}): {credit_score} -> {'✅' if credit_ok else '❌'}")
            print(f"  Employment (>={self.min_employment_months} months): {employment_months} -> {'✅' if employment_ok else '❌'}")
            print(f"  Debt Ratio (<={self.max_debt_ratio:.1%}): {new_debt_ratio:.1%} -> {'✅' if debt_ratio_ok else '❌'}")
            print(f"  Loan Amount (<=5x income): {loan_amount:,} -> {'✅' if loan_amount_ok else '❌'}")
            
            # Decision logic
            all_criteria = [age_ok, income_ok, credit_ok, employment_ok, debt_ratio_ok, loan_amount_ok]
            
            if all(all_criteria):
                # Determine interest rate based on risk factors
                if credit_score >= 750 and new_debt_ratio <= 0.2:
                    interest_rate = 8.0
                    risk_level = "Low"
                elif credit_score >= 700 and new_debt_ratio <= 0.3:
                    interest_rate = 10.0
                    risk_level = "Medium"
                else:
                    interest_rate = 12.0
                    risk_level = "High"
                
                # Calculate monthly payment
                monthly_rate = interest_rate / 100 / 12
                months = 60  # 5 years
                monthly_payment = loan_amount * (monthly_rate * (1 + monthly_rate)**months) / ((1 + monthly_rate)**months - 1)
                
                return {
                    "approved": True,
                    "loan_amount": loan_amount,
                    "interest_rate": interest_rate,
                    "monthly_payment": round(monthly_payment),
                    "risk_level": risk_level,
                    "reason": "All criteria met"
                }
            
            else:
                # Identify failed criteria
                failed_criteria = []
                if not age_ok:
                    failed_criteria.append("Age not in valid range")
                if not income_ok:
                    failed_criteria.append("Income too low")
                if not credit_ok:
                    failed_criteria.append("Credit score too low")
                if not employment_ok:
                    failed_criteria.append("Employment period too short")
                if not debt_ratio_ok:
                    failed_criteria.append("Debt ratio too high")
                if not loan_amount_ok:
                    failed_criteria.append("Loan amount too high")
                
                return {
                    "approved": False,
                    "reason": "; ".join(failed_criteria)
                }
                
        except Exception as e:
            return {
                "approved": False,
                "reason": f"Error processing application: {str(e)}"
            }

# Test loan approval system
loan_system = LoanApprovalSystem()

applications = [
    {
        "name": "Alice Premium",
        "age": 35,
        "income": 12000000,
        "credit_score": 760,
        "employment_months": 36,
        "existing_debt": 2000000,
        "loan_amount": 50000000
    },
    {
        "name": "Bob Average",
        "age": 28,
        "income": 6000000,
        "credit_score": 680,
        "employment_months": 18,
        "existing_debt": 1500000,
        "loan_amount": 25000000
    },
    {
        "name": "Charlie Risk",
        "age": 22,
        "income": 4000000,
        "credit_score": 620,
        "employment_months": 8,
        "existing_debt": 3000000,
        "loan_amount": 30000000
    }
]

for app in applications:
    result = loan_system.evaluate_loan_application(app)
    
    print(f"\n{'='*50}")
    print(f"DECISION: {'APPROVED' if result['approved'] else 'REJECTED'}")
    
    if result['approved']:
        print(f"Loan Amount: Rp{result['loan_amount']:,}")
        print(f"Interest Rate: {result['interest_rate']}% per year")
        print(f"Monthly Payment: Rp{result['monthly_payment']:,}")
        print(f"Risk Level: {result['risk_level']}")
    else:
        print(f"Reason: {result['reason']}")

print(f"\n{'='*60}")
print("    PRAKTIKUM SELESAI")
print("="*60)
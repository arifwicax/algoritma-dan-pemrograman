# Games dan Simulasi dengan Loops
# Interactive games and simulations using Python loops

import random
import time
import math

print("=" * 60)
print("    GAMES & SIMULASI DENGAN LOOPS")
print("=" * 60)

# ===== GAME 1: TEBAK ANGKA =====
def tebak_angka():
    """Game tebak angka dengan loop"""
    print("\n🎮 GAME TEBAK ANGKA")
    print("-" * 20)
    
    angka_rahasia = random.randint(1, 100)
    max_attempts = 7
    attempts = 0
    
    print("Saya menyimpan angka antara 1-100")
    print(f"Anda punya {max_attempts} kesempatan!")
    
    # Untuk demo, kita simulasi beberapa tebakan
    demo_guesses = [50, 75, 62, 68, 65, 67, angka_rahasia]
    
    while attempts < max_attempts:
        attempts += 1
        
        # Simulasi input (dalam praktik nyata gunakan input())
        if attempts <= len(demo_guesses):
            tebakan = demo_guesses[attempts - 1]
            print(f"\nPercobaan {attempts}: {tebakan}")
        else:
            break
        
        if tebakan == angka_rahasia:
            print("🎉 SELAMAT! Anda menang!")
            if attempts == 1:
                print("   Incredible! Langsung tepat!")
            elif attempts <= 3:
                print("   Excellent! Sangat bagus!")
            else:
                print("   Good job!")
            break
        elif tebakan < angka_rahasia:
            print("📈 Terlalu kecil! Coba angka yang lebih besar")
        else:
            print("📉 Terlalu besar! Coba angka yang lebih kecil")
        
        print(f"   Sisa kesempatan: {max_attempts - attempts}")
    
    else:
        print(f"\n💔 Game Over! Angka rahasia adalah {angka_rahasia}")

# ===== GAME 2: ROCK PAPER SCISSORS =====
def rock_paper_scissors():
    """Game Batu Gunting Kertas"""
    print("\n🎮 ROCK PAPER SCISSORS")
    print("-" * 25)
    
    choices = ["rock", "paper", "scissors"]
    choice_emojis = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}
    
    player_score = 0
    computer_score = 0
    rounds = 5
    
    print(f"Best of {rounds} rounds!")
    print("Choices: rock, paper, scissors\n")
    
    # Simulasi permainan
    player_choices = ["rock", "paper", "scissors", "rock", "paper"]
    
    for round_num in range(1, rounds + 1):
        print(f"Round {round_num}:")
        
        # Simulasi pilihan player
        player_choice = player_choices[round_num - 1]
        computer_choice = random.choice(choices)
        
        print(f"  Player: {choice_emojis[player_choice]} {player_choice}")
        print(f"  Computer: {choice_emojis[computer_choice]} {computer_choice}")
        
        # Determine winner
        if player_choice == computer_choice:
            print("  Result: TIE!")
        elif (
            (player_choice == "rock" and computer_choice == "scissors") or
            (player_choice == "paper" and computer_choice == "rock") or
            (player_choice == "scissors" and computer_choice == "paper")
        ):
            print("  Result: PLAYER WINS!")
            player_score += 1
        else:
            print("  Result: COMPUTER WINS!")
            computer_score += 1
        
        print(f"  Score - Player: {player_score}, Computer: {computer_score}")
        print()
    
    # Final result
    print("🏆 FINAL RESULT:")
    if player_score > computer_score:
        print(f"   PLAYER WINS! ({player_score}-{computer_score})")
    elif computer_score > player_score:
        print(f"   COMPUTER WINS! ({computer_score}-{player_score})")
    else:
        print(f"   IT'S A TIE! ({player_score}-{computer_score})")

# ===== SIMULASI 1: SIMULASI DADU =====
def simulasi_dadu():
    """Simulasi pelemparan dadu"""
    print("\n🎲 SIMULASI DADU")
    print("-" * 18)
    
    jumlah_lemparan = 1000
    hasil = {i: 0 for i in range(1, 7)}
    
    print(f"Melempar dadu {jumlah_lemparan} kali...")
    
    for _ in range(jumlah_lemparan):
        angka = random.randint(1, 6)
        hasil[angka] += 1
    
    print(f"\nHasil setelah {jumlah_lemparan} lemparan:")
    print("Angka | Frekuensi | Persentase | Visualisasi")
    print("-" * 45)
    
    for angka in range(1, 7):
        frekuensi = hasil[angka]
        persentase = (frekuensi / jumlah_lemparan) * 100
        bar = "█" * int(persentase / 2)  # Scale down for display
        
        print(f"  {angka}   |    {frekuensi:3d}    |   {persentase:5.1f}%   | {bar}")
    
    # Cek keseimbangan
    expected = jumlah_lemparan / 6
    max_deviation = max(abs(hasil[i] - expected) for i in range(1, 7))
    
    print(f"\nExpected frequency: {expected:.1f}")
    print(f"Max deviation: {max_deviation:.1f}")
    
    if max_deviation < expected * 0.1:
        print("✅ Distribusi sangat seimbang!")
    elif max_deviation < expected * 0.2:
        print("✅ Distribusi cukup seimbang")
    else:
        print("⚠️ Distribusi kurang seimbang")

# ===== SIMULASI 2: PERTUMBUHAN POPULASI =====
def simulasi_populasi():
    """Simulasi pertumbuhan populasi"""
    print("\n📈 SIMULASI PERTUMBUHAN POPULASI")
    print("-" * 35)
    
    initial_population = 1000
    growth_rate = 0.05  # 5% per tahun
    years = 20
    
    population = initial_population
    
    print(f"Populasi awal: {initial_population:,}")
    print(f"Tingkat pertumbuhan: {growth_rate*100}% per tahun")
    print(f"Simulasi untuk {years} tahun\n")
    
    print("Tahun |  Populasi   | Pertumbuhan | Grafik")
    print("-" * 50)
    
    for year in range(1, years + 1):
        new_population = int(population * (1 + growth_rate))
        growth = new_population - population
        
        # Simple bar chart
        bar_length = int(new_population / 1000)
        bar = "█" * min(bar_length, 30)  # Limit bar length
        
        print(f" {year:2d}   | {new_population:8,} |    +{growth:4,}    | {bar}")
        
        population = new_population
    
    print(f"\nSetelah {years} tahun:")
    print(f"Populasi akhir: {population:,}")
    print(f"Total pertumbuhan: {population - initial_population:,}")
    print(f"Peningkatan: {((population / initial_population) - 1) * 100:.1f}%")

# ===== SIMULASI 3: RANDOM WALK =====
def random_walk_2d():
    """Simulasi random walk 2D"""
    print("\n🚶 RANDOM WALK 2D SIMULATION")
    print("-" * 30)
    
    steps = 100
    x, y = 0, 0
    positions = [(x, y)]
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # Up, Right, Down, Left
    direction_names = ["↑", "→", "↓", "←"]
    
    print(f"Starting at origin (0, 0)")
    print(f"Taking {steps} random steps...\n")
    
    max_distance = 0
    furthest_point = (0, 0)
    
    for step in range(1, steps + 1):
        # Random direction
        dx, dy = random.choice(directions)
        x += dx
        y += dy
        positions.append((x, y))
        
        # Calculate distance from origin
        distance = math.sqrt(x*x + y*y)
        if distance > max_distance:
            max_distance = distance
            furthest_point = (x, y)
        
        # Show some steps
        if step <= 10 or step % 20 == 0:
            direction_idx = directions.index((dx, dy))
            direction_symbol = direction_names[direction_idx]
            print(f"Step {step:2d}: {direction_symbol} -> ({x:3d}, {y:3d}) | Distance: {distance:.2f}")
    
    print(f"\nFinal Results after {steps} steps:")
    print(f"Final position: ({x}, {y})")
    print(f"Final distance from origin: {math.sqrt(x*x + y*y):.2f}")
    print(f"Furthest point reached: {furthest_point}")
    print(f"Maximum distance: {max_distance:.2f}")
    
    # Simple visualization (text-based)
    print(f"\nPath visualization (showing every 10th step):")
    grid_size = 10
    grid = [['.' for _ in range(grid_size)] for _ in range(grid_size)]
    center = grid_size // 2
    
    # Mark origin
    if 0 <= center < grid_size:
        grid[center][center] = 'O'
    
    # Mark some positions
    for i in range(0, len(positions), len(positions)//20):  # Show ~20 points
        px, py = positions[i]
        grid_x = center + px
        grid_y = center - py  # Flip Y for display
        
        if 0 <= grid_x < grid_size and 0 <= grid_y < grid_size:
            if grid[grid_y][grid_x] == '.':
                grid[grid_y][grid_x] = '*'
            elif grid[grid_y][grid_x] == 'O':
                grid[grid_y][grid_x] = 'S'  # Start
    
    # Mark final position
    final_x = center + x
    final_y = center - y
    if 0 <= final_x < grid_size and 0 <= final_y < grid_size:
        grid[final_y][final_x] = 'E'
    
    for row in grid:
        print('   ' + ' '.join(row))
    
    print("\n   Legend: O=Origin, S=Start, *=Path, E=End")

# ===== SIMULASI 4: MONTE CARLO PI =====
def monte_carlo_pi():
    """Estimasi nilai Pi menggunakan metode Monte Carlo"""
    print("\n🎯 ESTIMASI π DENGAN MONTE CARLO")
    print("-" * 35)
    
    total_points = 100000
    inside_circle = 0
    
    print(f"Generating {total_points:,} random points...")
    
    # Show progress every 10%
    for i in range(1, total_points + 1):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        
        # Check if point is inside unit circle
        if x*x + y*y <= 1:
            inside_circle += 1
        
        # Progress update
        if i % (total_points // 10) == 0:
            current_pi = 4 * inside_circle / i
            percentage = (i / total_points) * 100
            print(f"  {percentage:3.0f}% complete: π ≈ {current_pi:.6f}")
    
    estimated_pi = 4 * inside_circle / total_points
    actual_pi = math.pi
    error = abs(estimated_pi - actual_pi)
    error_percentage = (error / actual_pi) * 100
    
    print(f"\nResults:")
    print(f"Points inside circle: {inside_circle:,}")
    print(f"Points outside circle: {total_points - inside_circle:,}")
    print(f"Estimated π: {estimated_pi:.6f}")
    print(f"Actual π: {actual_pi:.6f}")
    print(f"Error: {error:.6f} ({error_percentage:.4f}%)")

# ===== SISTEM MENU =====
def main_menu():
    """Menu utama untuk memilih game/simulasi"""
    options = {
        "1": ("Tebak Angka", tebak_angka),
        "2": ("Rock Paper Scissors", rock_paper_scissors),
        "3": ("Simulasi Dadu", simulasi_dadu),
        "4": ("Simulasi Populasi", simulasi_populasi),
        "5": ("Random Walk 2D", random_walk_2d),
        "6": ("Monte Carlo Pi", monte_carlo_pi),
    }
    
    while True:
        print("\n🎮 MENU GAMES & SIMULASI")
        print("=" * 30)
        for key, (name, _) in options.items():
            print(f"{key}. {name}")
        print("0. Keluar")
        print("-" * 30)
        
        # Untuk demo, kita jalankan semua satu per satu
        print("Demo mode: Menjalankan semua games/simulasi...\n")
        
        for key, (name, func) in options.items():
            print(f"\n{'='*60}")
            print(f"MENJALANKAN: {name.upper()}")
            print('='*60)
            func()
            print(f"\n{name} selesai!")
            time.sleep(1)  # Pause between demos
        
        print(f"\n{'='*60}")
        print("SEMUA DEMO SELESAI!")
        print("Dalam implementasi nyata, user dapat memilih menu.")
        print('='*60)
        break

# Jalankan semua demos
if __name__ == "__main__":
    print("🚀 Memulai Demo Games & Simulasi...")
    print("   Semua menggunakan konsep loops yang telah dipelajari!")
    
    main_menu()
    
    print("\n🎓 PEMBELAJARAN:")
    print("- For loops untuk iterasi tetap (rounds, steps)")
    print("- While loops untuk kondisi dinamis (game loop)")
    print("- Nested loops untuk grid/matrix operations")
    print("- Loop control (break/continue) untuk game logic")
    print("- Random + loops untuk simulasi Monte Carlo")
    print("- Counter loops untuk progress tracking")
    
    print("\n✨ Anda telah melihat berbagai aplikasi loops dalam:")
    print("   Games, Simulasi, Visualisasi, dan Algoritma!")
# Praktikum Week 7 - Perulangan Lanjutan (Advanced Loops)
# Advanced loop techniques, algorithms, and optimizations

import time
import random
import itertools
from typing import Generator, List, Tuple
import sys

print("=" * 70)
print("    PRAKTIKUM PERULANGAN LANJUTAN (ADVANCED LOOPS)")
print("=" * 70)

# ===== BAGIAN 1: NESTED LOOPS & MATRIX OPERATIONS =====
print("\n1. NESTED LOOPS & MATRIX OPERATIONS")
print("-" * 45)

def matrix_operations():
    """Demonstrasi operasi matriks dengan nested loops"""
    
    print("a) Matrix Multiplication:")
    A = [[1, 2, 3],
         [4, 5, 6]]
    
    B = [[7, 8],
         [9, 10],
         [11, 12]]
    
    print(f"   Matrix A: {A}")
    print(f"   Matrix B: {B}")
    
    # Manual matrix multiplication
    rows_A, cols_A = len(A), len(A[0])
    rows_B, cols_B = len(B), len(B[0])
    
    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]
    
    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                result[i][j] += A[i][k] * B[k][j]
    
    print(f"   Result A × B: {result}")
    
    print("\nb) Matrix Transpose:")
    matrix = [[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12]]
    
    print(f"   Original: {matrix}")
    
    # Transpose using nested loops
    transposed = [[matrix[row][col] for row in range(len(matrix))] 
                  for col in range(len(matrix[0]))]
    
    print(f"   Transposed: {transposed}")

matrix_operations()

print("\nc) Pattern Generation:")
def generate_advanced_patterns():
    """Generate complex patterns with nested loops"""
    
    # Diamond pattern
    print("   Diamond Pattern (n=5):")
    n = 5
    for i in range(n):
        spaces = " " * (n - i - 1)
        stars = "*" * (2 * i + 1)
        print(f"     {spaces}{stars}")
    
    for i in range(n - 2, -1, -1):
        spaces = " " * (n - i - 1)
        stars = "*" * (2 * i + 1)
        print(f"     {spaces}{stars}")
    
    # Pascal's Triangle
    print("\n   Pascal's Triangle (5 rows):")
    def pascal_coefficient(n, k):
        if k == 0 or k == n:
            return 1
        return pascal_coefficient(n-1, k-1) + pascal_coefficient(n-1, k)
    
    rows = 5
    for i in range(rows):
        spaces = " " * (rows - i)
        line = ""
        for j in range(i + 1):
            coeff = pascal_coefficient(i, j)
            line += f"{coeff:2} "
        print(f"     {spaces}{line}")

generate_advanced_patterns()

print("\n" + "=" * 70)

# ===== BAGIAN 2: LIST COMPREHENSION LANJUTAN =====
print("\n2. LIST COMPREHENSION LANJUTAN")
print("-" * 35)

def advanced_list_comprehension():
    """Advanced list comprehension techniques"""
    
    print("a) Multi-dimensional List Comprehension:")
    # Create 3x3 multiplication table
    mult_table = [[i * j for j in range(1, 4)] for i in range(1, 4)]
    print(f"   3x3 Mult Table: {mult_table}")
    
    # Flatten 2D list
    matrix_2d = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened = [item for row in matrix_2d for item in row]
    print(f"   Flattened: {flattened}")
    
    print("\nb) Conditional List Comprehension:")
    numbers = range(1, 21)
    
    # Multiple conditions
    special_numbers = [x for x in numbers 
                      if x % 3 == 0 
                      if x % 2 != 0 
                      if x > 5]
    print(f"   Odd multiples of 3 > 5: {special_numbers}")
    
    # Conditional expression
    processed = [x if x % 2 == 0 else x * 2 for x in range(10)]
    print(f"   Conditional processing: {processed}")
    
    print("\nc) Dictionary & Set Comprehension:")
    words = ["python", "java", "javascript", "go", "rust"]
    
    # Dictionary comprehension
    word_lengths = {word: len(word) for word in words}
    print(f"   Word lengths: {word_lengths}")
    
    # Set comprehension
    unique_lengths = {len(word) for word in words}
    print(f"   Unique lengths: {unique_lengths}")
    
    # Nested dictionary comprehension
    char_analysis = {
        word: {
            'length': len(word),
            'vowels': sum(1 for char in word if char.lower() in 'aeiou'),
            'consonants': sum(1 for char in word if char.lower() not in 'aeiou' and char.isalpha())
        }
        for word in words
    }
    
    print("   Character analysis:")
    for word, stats in char_analysis.items():
        print(f"     {word}: {stats}")

advanced_list_comprehension()

print("\n" + "=" * 70)

# ===== BAGIAN 3: GENERATORS & ITERATORS =====
print("\n3. GENERATORS & ITERATORS")
print("-" * 30)

def generator_examples():
    """Demonstrasi generators dan iterators"""
    
    print("a) Generator Functions:")
    
    def fibonacci_generator(limit):
        """Generate fibonacci sequence"""
        a, b = 0, 1
        count = 0
        while count < limit:
            yield a
            a, b = b, a + b
            count += 1
    
    fib_gen = fibonacci_generator(10)
    fib_list = list(fib_gen)
    print(f"   Fibonacci (10): {fib_list}")
    
    def prime_generator(limit):
        """Generate prime numbers"""
        def is_prime(n):
            if n < 2:
                return False
            for i in range(2, int(n**0.5) + 1):
                if n % i == 0:
                    return False
            return True
        
        count = 0
        num = 2
        while count < limit:
            if is_prime(num):
                yield num
                count += 1
            num += 1
    
    primes = list(prime_generator(10))
    print(f"   First 10 primes: {primes}")
    
    print("\nb) Memory Efficiency Comparison:")
    
    def memory_comparison():
        n = 10000
        
        # List comprehension (stores all in memory)
        list_comp = [x**2 for x in range(n)]
        list_size = sys.getsizeof(list_comp)
        
        # Generator expression (lazy evaluation)
        gen_exp = (x**2 for x in range(n))
        gen_size = sys.getsizeof(gen_exp)
        
        print(f"   List comprehension: {list_size:,} bytes")
        print(f"   Generator expression: {gen_size:,} bytes")
        print(f"   Memory savings: {list_size - gen_size:,} bytes ({((list_size-gen_size)/list_size)*100:.1f}%)")
    
    memory_comparison()
    
    print("\nc) Custom Iterator:")
    
    class CountDown:
        """Custom countdown iterator"""
        def __init__(self, start):
            self.start = start
        
        def __iter__(self):
            return self
        
        def __next__(self):
            if self.start <= 0:
                raise StopIteration
            self.start -= 1
            return self.start + 1
    
    print("   Custom countdown from 5:")
    countdown = CountDown(5)
    for num in countdown:
        print(f"     {num}")
    
    print("\nd) Generator with State:")
    
    def running_average():
        """Generator that maintains running average"""
        total = 0
        count = 0
        
        while True:
            value = yield (total / count if count > 0 else 0)
            if value is not None:
                total += value
                count += 1
    
    avg_gen = running_average()
    next(avg_gen)  # Initialize
    
    test_values = [10, 20, 30, 40, 50]
    print("   Running average:")
    for val in test_values:
        avg = avg_gen.send(val)
        print(f"     After adding {val}: average = {avg:.2f}")

generator_examples()

print("\n" + "=" * 70)

# ===== BAGIAN 4: ITERTOOLS MASTERY =====
print("\n4. ITERTOOLS MASTERY")
print("-" * 25)

def itertools_examples():
    """Advanced itertools usage"""
    
    print("a) Combinations & Permutations:")
    colors = ['red', 'blue', 'green', 'yellow']
    
    # Combinations
    print(f"   Colors: {colors}")
    combo_2 = list(itertools.combinations(colors, 2))
    print(f"   Combinations (2): {combo_2[:5]}... (showing first 5)")
    
    # Permutations
    perm_2 = list(itertools.permutations(colors[:3], 2))
    print(f"   Permutations (2 from 3): {perm_2}")
    
    # Product (Cartesian product)
    sizes = ['S', 'M', 'L']
    colors_small = ['red', 'blue']
    products = list(itertools.product(colors_small, sizes))
    print(f"   Product (colors × sizes): {products}")
    
    print("\nb) Infinite Iterators:")
    
    # Count
    counter = itertools.count(10, 2)  # Start at 10, step by 2
    first_5_counts = [next(counter) for _ in range(5)]
    print(f"   Count(10, 2) first 5: {first_5_counts}")
    
    # Cycle
    cycle_gen = itertools.cycle(['A', 'B', 'C'])
    first_10_cycles = [next(cycle_gen) for _ in range(10)]
    print(f"   Cycle ABC (first 10): {first_10_cycles}")
    
    # Repeat
    repeated = list(itertools.repeat('Hello', 3))
    print(f"   Repeat 'Hello' 3x: {repeated}")
    
    print("\nc) Filtering & Grouping:")
    
    # Chain - combine multiple iterables
    list1 = [1, 2, 3]
    list2 = ['a', 'b', 'c']
    list3 = [True, False]
    chained = list(itertools.chain(list1, list2, list3))
    print(f"   Chain: {chained}")
    
    # Compress - filter with boolean mask
    data = ['A', 'B', 'C', 'D', 'E', 'F']
    mask = [1, 0, 1, 1, 0, 1]
    compressed = list(itertools.compress(data, mask))
    print(f"   Compress with mask {mask}: {compressed}")
    
    # Groupby
    data = [1, 1, 2, 2, 2, 3, 3, 1, 1, 4, 4]
    print(f"   Data: {data}")
    print("   Groupby consecutive:")
    for key, group in itertools.groupby(data):
        group_list = list(group)
        print(f"     {key}: {group_list} (count: {len(group_list)})")
    
    print("\nd) Advanced Filtering:")
    
    numbers = [1, 3, 5, 8, 9, 11, 13, 16, 17, 19]
    
    # Takewhile
    less_than_10 = list(itertools.takewhile(lambda x: x < 10, numbers))
    print(f"   Takewhile < 10: {less_than_10}")
    
    # Dropwhile
    after_first_even = list(itertools.dropwhile(lambda x: x % 2 != 0, numbers))
    print(f"   After first even: {after_first_even}")
    
    # Filterfalse (opposite of filter)
    not_multiples_of_3 = list(itertools.filterfalse(lambda x: x % 3 == 0, numbers))
    print(f"   Not multiples of 3: {not_multiples_of_3}")
    
    # Islice (slicing for iterables)
    infinite_squares = (x**2 for x in itertools.count(1))
    first_10_squares = list(itertools.islice(infinite_squares, 10))
    print(f"   First 10 squares: {first_10_squares}")

itertools_examples()

print("\n" + "=" * 70)

# ===== BAGIAN 5: ALGORITHMIC IMPLEMENTATIONS =====
print("\n5. ALGORITHMIC IMPLEMENTATIONS")
print("-" * 37)

def sorting_algorithms():
    """Implementation of sorting algorithms with loops"""
    
    print("a) Sorting Algorithms:")
    
    def bubble_sort_with_optimization(arr):
        """Optimized bubble sort with early termination"""
        arr = arr.copy()
        n = len(arr)
        comparisons = 0
        swaps = 0
        
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                comparisons += 1
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swaps += 1
                    swapped = True
            
            if not swapped:  # Array is sorted
                break
        
        return arr, comparisons, swaps
    
    def selection_sort(arr):
        """Selection sort implementation"""
        arr = arr.copy()
        n = len(arr)
        comparisons = 0
        swaps = 0
        
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                comparisons += 1
                if arr[j] < arr[min_idx]:
                    min_idx = j
            
            if min_idx != i:
                arr[i], arr[min_idx] = arr[min_idx], arr[i]
                swaps += 1
        
        return arr, comparisons, swaps
    
    # Test sorting algorithms
    test_data = [64, 34, 25, 12, 22, 11, 90, 5]
    print(f"   Original: {test_data}")
    
    bubble_result, bubble_comp, bubble_swaps = bubble_sort_with_optimization(test_data)
    print(f"   Bubble Sort: {bubble_result}")
    print(f"     Comparisons: {bubble_comp}, Swaps: {bubble_swaps}")
    
    selection_result, selection_comp, selection_swaps = selection_sort(test_data)
    print(f"   Selection Sort: {selection_result}")
    print(f"     Comparisons: {selection_comp}, Swaps: {selection_swaps}")

def searching_algorithms():
    """Implementation of searching algorithms"""
    
    print("\nb) Searching Algorithms:")
    
    def linear_search_with_stats(arr, target):
        """Linear search with statistics"""
        comparisons = 0
        for i, item in enumerate(arr):
            comparisons += 1
            if item == target:
                return i, comparisons
        return -1, comparisons
    
    def binary_search_with_stats(arr, target):
        """Binary search with statistics"""
        left, right = 0, len(arr) - 1
        comparisons = 0
        
        while left <= right:
            mid = (left + right) // 2
            comparisons += 1
            
            if arr[mid] == target:
                return mid, comparisons
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return -1, comparisons
    
    # Test searches
    sorted_array = [2, 5, 8, 12, 16, 23, 38, 45, 56, 67, 78, 89, 94]
    target = 45
    
    print(f"   Array: {sorted_array}")
    print(f"   Searching for: {target}")
    
    linear_idx, linear_comp = linear_search_with_stats(sorted_array, target)
    print(f"   Linear Search: index {linear_idx}, comparisons {linear_comp}")
    
    binary_idx, binary_comp = binary_search_with_stats(sorted_array, target)
    print(f"   Binary Search: index {binary_idx}, comparisons {binary_comp}")
    print(f"   Binary search used {linear_comp - binary_comp} fewer comparisons")

def two_pointers_technique():
    """Two pointers technique examples"""
    
    print("\nc) Two Pointers Technique:")
    
    def find_pair_sum(arr, target):
        """Find pair that sums to target in sorted array"""
        left, right = 0, len(arr) - 1
        steps = 0
        
        while left < right:
            steps += 1
            current_sum = arr[left] + arr[right]
            
            if current_sum == target:
                return (left, right), arr[left], arr[right], steps
            elif current_sum < target:
                left += 1
            else:
                right -= 1
        
        return None, None, None, steps
    
    def remove_duplicates_inplace(arr):
        """Remove duplicates from sorted array in-place"""
        if not arr:
            return 0
        
        write_idx = 1
        for read_idx in range(1, len(arr)):
            if arr[read_idx] != arr[read_idx - 1]:
                arr[write_idx] = arr[read_idx]
                write_idx += 1
        
        return write_idx  # New length
    
    # Test two pointers
    sorted_arr = [1, 2, 3, 4, 6, 8, 9, 14, 15]
    target_sum = 17
    
    indices, val1, val2, steps = find_pair_sum(sorted_arr, target_sum)
    if indices:
        print(f"   Found pair: {val1} + {val2} = {target_sum} (indices {indices}) in {steps} steps")
    else:
        print(f"   No pair found for sum {target_sum} after {steps} steps")
    
    # Test duplicate removal
    dup_array = [1, 1, 2, 2, 2, 3, 4, 4, 5, 5, 5]
    print(f"   Array with duplicates: {dup_array}")
    new_length = remove_duplicates_inplace(dup_array)
    print(f"   After removing duplicates: {dup_array[:new_length]} (length: {new_length})")

sorting_algorithms()
searching_algorithms()
two_pointers_technique()

print("\n" + "=" * 70)

# ===== BAGIAN 6: PERFORMANCE OPTIMIZATION =====
print("\n6. PERFORMANCE OPTIMIZATION")
print("-" * 35)

def performance_comparisons():
    """Compare performance of different loop techniques"""
    
    print("a) Loop Performance Comparison:")
    
    def time_function(func, *args, **kwargs):
        """Utility to time function execution"""
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        return result, end - start
    
    # Test data
    size = 50000
    data = list(range(size))
    
    # Method 1: Basic for loop
    def basic_for_loop(data):
        result = []
        for x in data:
            if x % 2 == 0:
                result.append(x * x)
        return result
    
    # Method 2: List comprehension
    def list_comprehension_method(data):
        return [x * x for x in data if x % 2 == 0]
    
    # Method 3: Generator with list()
    def generator_method(data):
        return list(x * x for x in data if x % 2 == 0)
    
    # Method 4: Filter + map
    def filter_map_method(data):
        evens = filter(lambda x: x % 2 == 0, data)
        return list(map(lambda x: x * x, evens))
    
    methods = [
        ("Basic for loop", basic_for_loop),
        ("List comprehension", list_comprehension_method),
        ("Generator expression", generator_method),
        ("Filter + map", filter_map_method)
    ]
    
    results = []
    for name, method in methods:
        result, exec_time = time_function(method, data)
        results.append((name, exec_time, len(result)))
        print(f"   {name:20}: {exec_time:.4f}s ({len(result):,} results)")
    
    # Find fastest
    fastest = min(results, key=lambda x: x[1])
    print(f"   Fastest method: {fastest[0]} ({fastest[1]:.4f}s)")
    
    print("\nb) Memory Usage Comparison:")
    
    def memory_usage_demo():
        """Demonstrate memory usage differences"""
        
        # Large list comprehension
        large_list = [x**2 for x in range(100000)]
        list_memory = sys.getsizeof(large_list)
        
        # Generator expression
        large_gen = (x**2 for x in range(100000))
        gen_memory = sys.getsizeof(large_gen)
        
        print(f"   List (100k items): {list_memory:,} bytes")
        print(f"   Generator: {gen_memory:,} bytes")
        print(f"   Memory ratio: {list_memory / gen_memory:.1f}x")
        
        # Demonstrate generator consumption
        gen_sum = sum(large_gen)  # Generator consumed here
        print(f"   Generator sum: {gen_sum:,}")
        
        # Try to reuse generator (will be empty)
        try:
            gen_sum2 = sum(large_gen)
            print(f"   Generator reuse sum: {gen_sum2}")
        except:
            print("   Generator exhausted after first use")
    
    memory_usage_demo()
    
    print("\nc) Optimization Tips in Action:")
    
    def optimization_examples():
        """Show optimization techniques"""
        
        # Tip 1: Avoid repeated attribute lookup
        data = list(range(10000))
        
        def slow_method():
            result = []
            for item in data:
                result.append(item)  # Repeated method lookup
        
        def fast_method():
            result = []
            append_func = result.append  # Cache method
            for item in data:
                append_func(item)
        
        _, slow_time = time_function(slow_method)
        _, fast_time = time_function(fast_method)
        
        print(f"   Method lookup - Slow: {slow_time:.4f}s, Fast: {fast_time:.4f}s")
        print(f"     Improvement: {slow_time/fast_time:.1f}x faster")
        
        # Tip 2: Use set for membership testing
        search_list = list(range(1000))
        search_set = set(search_list)
        targets = [100, 500, 999, 1500]  # Some not in collection
        
        def search_in_list():
            return [target for target in targets if target in search_list]
        
        def search_in_set():
            return [target for target in targets if target in search_set]
        
        _, list_time = time_function(search_in_list)
        _, set_time = time_function(search_in_set)
        
        print(f"   Membership test - List: {list_time:.6f}s, Set: {set_time:.6f}s")
        print(f"     Improvement: {list_time/set_time:.1f}x faster")
    
    optimization_examples()

performance_comparisons()

print("\n" + "=" * 70)

# ===== BAGIAN 7: REAL-WORLD APPLICATIONS =====
print("\n7. REAL-WORLD APPLICATIONS")
print("-" * 32)

def data_processing_pipeline():
    """Advanced data processing with generators"""
    
    print("a) Data Processing Pipeline:")
    
    # Simulate log data
    log_entries = [
        "2024-01-01 10:30:45 INFO User alice logged in",
        "2024-01-01 10:31:12 ERROR Database connection failed",
        "2024-01-01 10:31:45 INFO User alice logged out", 
        "2024-01-01 10:32:01 WARNING High memory usage: 85%",
        "2024-01-01 10:32:30 INFO User bob logged in",
        "2024-01-01 10:33:15 ERROR File not found: config.txt",
        "2024-01-01 10:33:45 INFO User bob logged out",
        "2024-01-01 10:34:20 WARNING Disk space low: 95%",
    ]
    
    def parse_log_line(line):
        """Parse a single log line"""
        parts = line.split(" ", 3)
        if len(parts) >= 4:
            return {
                "timestamp": f"{parts[0]} {parts[1]}",
                "level": parts[2],
                "message": parts[3]
            }
        return None
    
    def filter_by_level(entries, level):
        """Filter entries by log level"""
        for entry in entries:
            if entry and entry["level"] == level:
                yield entry
    
    def extract_user_actions(entries):
        """Extract user login/logout actions"""
        for entry in entries:
            if entry and ("logged in" in entry["message"] or "logged out" in entry["message"]):
                parts = entry["message"].split()
                if len(parts) >= 3:
                    user = parts[1]
                    action = "login" if "logged in" in entry["message"] else "logout"
                    yield {
                        "timestamp": entry["timestamp"],
                        "user": user,
                        "action": action
                    }
    
    # Process pipeline
    print("   Original log entries:")
    for entry in log_entries[:3]:  # Show first 3
        print(f"     {entry}")
    print(f"     ... and {len(log_entries)-3} more")
    
    # Parse all entries
    parsed_entries = [parse_log_line(line) for line in log_entries]
    
    # Filter ERROR entries
    error_entries = list(filter_by_level(parsed_entries, "ERROR"))
    print(f"\n   ERROR entries ({len(error_entries)}):")
    for entry in error_entries:
        print(f"     {entry['timestamp']}: {entry['message']}")
    
    # Extract user actions
    user_actions = list(extract_user_actions(parsed_entries))
    print(f"\n   User actions ({len(user_actions)}):")
    for action in user_actions:
        print(f"     {action['timestamp']}: {action['user']} {action['action']}")

def algorithm_timing_analysis():
    """Analysis of algorithm performance with different input sizes"""
    
    print("\nb) Algorithm Timing Analysis:")
    
    def bubble_sort(arr):
        arr = arr.copy()
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr
    
    def quick_sort(arr):
        if len(arr) <= 1:
            return arr
        
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        
        return quick_sort(left) + middle + quick_sort(right)
    
    sizes = [100, 500, 1000, 2000]
    
    print("   Algorithm performance comparison:")
    print("   Size    | Bubble Sort | Quick Sort  | Built-in")
    print("   --------|-------------|-------------|----------")
    
    for size in sizes:
        # Generate random data
        data = [random.randint(1, 1000) for _ in range(size)]
        
        # Time bubble sort (skip for large sizes)
        if size <= 1000:
            _, bubble_time = time_function(bubble_sort, data)
            bubble_str = f"{bubble_time:.4f}s"
        else:
            bubble_str = "too slow"
        
        # Time quick sort
        _, quick_time = time_function(quick_sort, data)
        
        # Time built-in sort
        _, builtin_time = time_function(sorted, data)
        
        print(f"   {size:4d}    | {bubble_str:11} | {quick_time:.4f}s    | {builtin_time:.4f}s")

def monte_carlo_simulation():
    """Monte Carlo simulation using generators"""
    
    print("\nc) Monte Carlo π Estimation:")
    
    def random_point_generator():
        """Generate random points in unit square"""
        while True:
            x = random.uniform(-1, 1)
            y = random.uniform(-1, 1)
            yield x, y
    
    def estimate_pi(num_points):
        """Estimate π using Monte Carlo method"""
        inside_circle = 0
        point_gen = random_point_generator()
        
        for i in range(num_points):
            x, y = next(point_gen)
            if x*x + y*y <= 1:
                inside_circle += 1
            
            # Show progress
            if i > 0 and (i + 1) % (num_points // 5) == 0:
                current_pi = 4 * inside_circle / (i + 1)
                progress = ((i + 1) / num_points) * 100
                print(f"     {progress:5.1f}% complete: π ≈ {current_pi:.6f}")
        
        return 4 * inside_circle / num_points
    
    # Run simulation
    num_points = 100000
    print(f"   Estimating π with {num_points:,} random points...")
    estimated_pi = estimate_pi(num_points)
    actual_pi = 3.141592653589793
    error = abs(estimated_pi - actual_pi)
    
    print(f"\n   Results:")
    print(f"     Estimated π: {estimated_pi:.6f}")
    print(f"     Actual π:    {actual_pi:.6f}")
    print(f"     Error:       {error:.6f} ({(error/actual_pi)*100:.4f}%)")

data_processing_pipeline()
algorithm_timing_analysis()
monte_carlo_simulation()

print("\n" + "=" * 70)

# ===== PENUTUP: SUMMARY & BEST PRACTICES =====
print("\n8. SUMMARY & BEST PRACTICES")
print("-" * 35)

def summarize_advanced_loops():
    """Summary of advanced loop concepts and best practices"""
    
    print("🎓 KONSEP YANG TELAH DIPELAJARI:")
    print("   ✅ Nested Loops & Matrix Operations")
    print("   ✅ List/Dict/Set Comprehensions")  
    print("   ✅ Generator Functions & Expressions")
    print("   ✅ Custom Iterators & Iterator Protocol")
    print("   ✅ Itertools for Advanced Iterations")
    print("   ✅ Algorithm Implementation (Sort/Search)")
    print("   ✅ Performance Optimization Techniques")
    print("   ✅ Real-world Applications")
    
    print("\n🚀 PERFORMANCE TIPS:")
    print("   • Use list comprehensions for simple transformations")
    print("   • Choose generators for large datasets or streams")
    print("   • Leverage itertools for complex iteration patterns")
    print("   • Cache frequently accessed attributes/methods")
    print("   • Use appropriate data structures (set for membership)")
    print("   • Prefer built-in functions over manual loops")
    print("   • Consider memory vs speed trade-offs")
    
    print("\n🔧 DEBUGGING STRATEGIES:")
    print("   • Break complex loops into smaller functions")
    print("   • Use assert statements for invariants")
    print("   • Add debug prints for complex iteration logic")
    print("   • Test with small datasets first")
    print("   • Profile code to identify bottlenecks")
    
    print("\n🎯 WHEN TO USE WHAT:")
    print("   • For Loop: Known iteration count, sequence processing")
    print("   • While Loop: Unknown iteration count, condition-based")
    print("   • List Comprehension: Transform/filter small-medium data")
    print("   • Generator: Large datasets, streaming data, memory constraints")
    print("   • Itertools: Complex iteration patterns, combinatorics")
    print("   • Nested Loops: 2D/3D data, matrix operations, pattern generation")
    
    print("\n📊 COMPLEXITY AWARENESS:")
    complexity_examples = {
        "Linear Search": "O(n)",
        "Binary Search": "O(log n)", 
        "Bubble Sort": "O(n²)",
        "Quick Sort": "O(n log n)",
        "List Comprehension": "O(n)",
        "Nested Loop": "O(n²) or higher",
        "Set Lookup": "O(1) average"
    }
    
    print("   Time Complexity Examples:")
    for operation, complexity in complexity_examples.items():
        print(f"     {operation:18}: {complexity}")

summarize_advanced_loops()

print(f"\n{'='*70}")
print("    🎉 SELAMAT! ANDA TELAH MENGUASAI PERULANGAN LANJUTAN!")
print("    Anda siap menggunakan loops untuk menyelesaikan masalah kompleks!")
print(f"{'='*70}")

# Final demonstration: putting it all together
print("\n🚀 FINAL DEMO: Combining All Concepts")
print("-" * 40)

def final_comprehensive_demo():
    """Final demo combining all advanced loop concepts"""
    
    # Generate data using generator
    def data_generator(n):
        for i in range(n):
            yield {
                "id": i,
                "value": random.randint(1, 100),
                "category": random.choice(['A', 'B', 'C'])
            }
    
    # Process with list comprehension and filtering
    data = list(data_generator(20))
    high_value_items = [item for item in data if item['value'] > 50]
    
    # Group using itertools
    sorted_data = sorted(high_value_items, key=lambda x: x['category'])
    grouped_data = {
        category: list(items) 
        for category, items in itertools.groupby(sorted_data, key=lambda x: x['category'])
    }
    
    # Analysis using nested loops and various techniques
    print("   Data Analysis Results:")
    for category, items in grouped_data.items():
        values = [item['value'] for item in items]
        avg_value = sum(values) / len(values)
        max_value = max(values)
        
        print(f"     Category {category}: {len(items)} items")
        print(f"       Average: {avg_value:.1f}, Max: {max_value}")
    
    print(f"\n   Total high-value items: {len(high_value_items)} out of {len(data)}")
    print("   🎯 Demo successfully combined generators, comprehensions,")
    print("      itertools, nested processing, and optimization techniques!")

final_comprehensive_demo()

print(f"\n{'='*70}")
print("    📚 PRAKTIKUM PERULANGAN LANJUTAN SELESAI!")
print("    Semua materi telah dikuasai dengan baik!")
print(f"{'='*70}")
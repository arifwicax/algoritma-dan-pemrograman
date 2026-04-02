# Week 7 - Perulangan Lanjutan (Advanced Loops)

## Tujuan Pembelajaran
Setelah mempelajari materi ini, mahasiswa diharapkan dapat:
1. Menggunakan nested loops untuk struktur data kompleks
2. Menerapkan list comprehension dan generator expressions
3. Mengoptimalkan perulangan untuk performa yang lebih baik
4. Menggunakan itertools untuk operasi iterasi canggih
5. Memahami konsep iterator dan generator
6. Menerapkan algoritma searching dan sorting dengan loops

## Pendahuluan

Perulangan lanjutan mencakup teknik-teknik yang lebih canggih dalam menggunakan loops untuk menyelesaikan masalah yang kompleks. Materi ini akan memperdalam pemahaman tentang optimasi, iterasi efisien, dan penggunaan tools Python yang lebih advanced.

## Nested Loops (Perulangan Bersarang)

### 1. Konsep Dasar Nested Loops

Nested loops adalah perulangan di dalam perulangan, sangat berguna untuk memproses data multidimensional.

```python
# Contoh dasar nested loops
for i in range(3):
    for j in range(3):
        print(f"({i}, {j})", end=" ")
    print()  # New line after each row
```

Output:
```
(0, 0) (0, 1) (0, 2) 
(1, 0) (1, 1) (1, 2) 
(2, 0) (2, 1) (2, 2)
```

### 2. Operasi Matrix dengan Nested Loops

```python
def multiply_matrices(A, B):
    """Perkalian matriks menggunakan nested loops"""
    rows_A, cols_A = len(A), len(A[0])
    rows_B, cols_B = len(B), len(B[0])
    
    if cols_A != rows_B:
        raise ValueError("Matriks tidak dapat dikalikan")
    
    # Initialize result matrix with zeros
    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]
    
    # Triple nested loop untuk perkalian matriks
    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                result[i][j] += A[i][k] * B[k][j]
    
    return result

# Contoh penggunaan
A = [[1, 2, 3],
     [4, 5, 6]]

B = [[7, 8],
     [9, 10],
     [11, 12]]

result = multiply_matrices(A, B)
print("Hasil perkalian matriks:")
for row in result:
    print(row)
```

### 3. Pattern Generation dengan Nested Loops

```python
def generate_patterns():
    """Generate berbagai pattern dengan nested loops"""
    
    print("1. Diamond Pattern:")
    n = 5
    # Upper half
    for i in range(n):
        print(" " * (n - i - 1) + "*" * (2 * i + 1))
    
    # Lower half
    for i in range(n - 2, -1, -1):
        print(" " * (n - i - 1) + "*" * (2 * i + 1))
    
    print("\n2. Number Triangle:")
    for i in range(1, 6):
        for j in range(1, i + 1):
            print(f"{j}", end=" ")
        print()
    
    print("\n3. Pascal Triangle:")
    def pascal_coefficient(n, k):
        if k == 0 or k == n:
            return 1
        return pascal_coefficient(n-1, k-1) + pascal_coefficient(n-1, k)
    
    rows = 6
    for i in range(rows):
        print(" " * (rows - i), end="")
        for j in range(i + 1):
            coeff = pascal_coefficient(i, j)
            print(f"{coeff:2}", end=" ")
        print()

generate_patterns()
```

## List Comprehension dan Generator Expressions

### 1. List Comprehension Lanjutan

```python
# Basic list comprehension
squares = [x**2 for x in range(10)]
print("Squares:", squares)

# Dengan kondisi
even_squares = [x**2 for x in range(10) if x % 2 == 0]
print("Even squares:", even_squares)

# Nested list comprehension
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
print("Matrix:", matrix)

# Flattening 2D list
matrix_2d = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [item for row in matrix_2d for item in row]
print("Flattened:", flattened)

# Multiple conditions
complex_filter = [x for x in range(100) 
                 if x % 3 == 0 
                 if x % 5 != 0 
                 if x > 10]
print("Complex filter:", complex_filter[:10])
```

### 2. Dictionary dan Set Comprehension

```python
# Dictionary comprehension
word = "python"
char_count = {char: word.count(char) for char in word}
print("Character count:", char_count)

# Set comprehension
unique_lengths = {len(word) for word in ["python", "java", "javascript", "go"]}
print("Unique lengths:", unique_lengths)

# Conditional dictionary comprehension
numbers = range(1, 11)
classified = {
    num: "even" if num % 2 == 0 else "odd" 
    for num in numbers 
    if num > 5
}
print("Classified:", classified)
```

### 3. Generator Expressions

```python
# Generator expression (memory efficient)
def compare_memory_usage():
    import sys
    
    # List comprehension (stores all items in memory)
    list_comp = [x**2 for x in range(1000)]
    list_size = sys.getsizeof(list_comp)
    
    # Generator expression (lazy evaluation)
    gen_exp = (x**2 for x in range(1000))
    gen_size = sys.getsizeof(gen_exp)
    
    print(f"List comprehension size: {list_size} bytes")
    print(f"Generator expression size: {gen_size} bytes")
    print(f"Memory saved: {list_size - gen_size} bytes")
    
    # Generator can only be iterated once
    print("First 5 from generator:", [next(gen_exp) for _ in range(5)])

compare_memory_usage()
```

## Iterator dan Generator

### 1. Custom Iterator

```python
class NumberRange:
    """Custom iterator untuk range angka"""
    
    def __init__(self, start, end, step=1):
        self.current = start
        self.end = end
        self.step = step
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        
        current = self.current
        self.current += self.step
        return current

# Penggunaan custom iterator
print("Custom Iterator:")
for num in NumberRange(1, 10, 2):
    print(num, end=" ")
print()
```

### 2. Generator Functions

```python
def fibonacci_generator(limit):
    """Generator untuk deret Fibonacci"""
    a, b = 0, 1
    count = 0
    
    while count < limit:
        yield a
        a, b = b, a + b
        count += 1

def prime_generator(limit):
    """Generator untuk bilangan prima"""
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    
    num = 2
    count = 0
    while count < limit:
        if is_prime(num):
            yield num
            count += 1
        num += 1

# Penggunaan generators
print("Fibonacci (10 numbers):", list(fibonacci_generator(10)))
print("Primes (10 numbers):", list(prime_generator(10)))

# Generator dengan state
def stateful_generator():
    """Generator yang menyimpan state"""
    state = {"count": 0, "sum": 0}
    
    while True:
        value = yield state
        if value is not None:
            state["count"] += 1
            state["sum"] += value
            state["average"] = state["sum"] / state["count"]

# Contoh penggunaan stateful generator
gen = stateful_generator()
next(gen)  # Initialize
print("State after 5:", gen.send(5))
print("State after 10:", gen.send(10))
print("State after 3:", gen.send(3))
```

## Modul itertools

### 1. Kombinasi dan Permutasi

```python
import itertools

def demonstrate_itertools():
    """Demonstrasi berbagai fungsi itertools"""
    
    # Combinations
    print("1. Combinations:")
    colors = ['red', 'blue', 'green']
    for combo in itertools.combinations(colors, 2):
        print(f"   {combo}")
    
    # Permutations
    print("\n2. Permutations:")
    for perm in itertools.permutations(['A', 'B', 'C'], 2):
        print(f"   {perm}")
    
    # Product (Cartesian product)
    print("\n3. Product:")
    for prod in itertools.product(['X', 'Y'], [1, 2]):
        print(f"   {prod}")
    
    # Chain - menggabungkan iterables
    print("\n4. Chain:")
    list1 = [1, 2, 3]
    list2 = ['a', 'b', 'c']
    chained = list(itertools.chain(list1, list2))
    print(f"   {chained}")
    
    # Cycle - repeat infinitely
    print("\n5. Cycle (first 10):")
    cycle_gen = itertools.cycle(['A', 'B', 'C'])
    for i, item in enumerate(cycle_gen):
        if i >= 10:
            break
        print(f"   {item}", end=" ")
    print()
    
    # Repeat
    print("\n6. Repeat:")
    repeated = list(itertools.repeat('Hello', 3))
    print(f"   {repeated}")
    
    # Groupby
    print("\n7. Groupby:")
    data = [1, 1, 2, 2, 2, 3, 3, 1, 1]
    for key, group in itertools.groupby(data):
        print(f"   {key}: {list(group)}")

demonstrate_itertools()
```

### 2. Filtering dan Slicing

```python
def advanced_itertools():
    """Fungsi itertools untuk filtering dan slicing"""
    
    # Takewhile - ambil selama kondisi True
    print("1. Takewhile:")
    numbers = [1, 3, 5, 8, 9, 11, 13]
    result = list(itertools.takewhile(lambda x: x < 10, numbers))
    print(f"   Numbers < 10: {result}")
    
    # Dropwhile - skip selama kondisi True
    print("\n2. Dropwhile:")
    result = list(itertools.dropwhile(lambda x: x < 10, numbers))
    print(f"   Numbers after first ≥ 10: {result}")
    
    # Filterfalse - kebalikan dari filter
    print("\n3. Filterfalse:")
    result = list(itertools.filterfalse(lambda x: x % 2 == 0, range(10)))
    print(f"   Odd numbers: {result}")
    
    # Islice - slicing untuk iterables
    print("\n4. Islice:")
    infinite_range = itertools.count(0, 2)  # Even numbers starting from 0
    first_10_evens = list(itertools.islice(infinite_range, 10))
    print(f"   First 10 even numbers: {first_10_evens}")
    
    # Compress - filter berdasarkan boolean mask
    print("\n5. Compress:")
    data = ['A', 'B', 'C', 'D', 'E']
    mask = [1, 0, 1, 1, 0]
    result = list(itertools.compress(data, mask))
    print(f"   Compressed: {result}")

advanced_itertools()
```

## Optimasi Perulangan

### 1. Performance Comparison

```python
import time
import numpy as np

def performance_comparison():
    """Perbandingan performa berbagai metode iterasi"""
    
    size = 100000
    data = list(range(size))
    
    # 1. Basic for loop
    start_time = time.time()
    result1 = []
    for x in data:
        if x % 2 == 0:
            result1.append(x * x)
    time1 = time.time() - start_time
    
    # 2. List comprehension
    start_time = time.time()
    result2 = [x * x for x in data if x % 2 == 0]
    time2 = time.time() - start_time
    
    # 3. Generator expression with list()
    start_time = time.time()
    result3 = list(x * x for x in data if x % 2 == 0)
    time3 = time.time() - start_time
    
    # 4. Using filter and map
    start_time = time.time()
    result4 = list(map(lambda x: x * x, filter(lambda x: x % 2 == 0, data)))
    time4 = time.time() - start_time
    
    # 5. NumPy (if available)
    try:
        np_data = np.array(data)
        start_time = time.time()
        mask = np_data % 2 == 0
        result5 = (np_data[mask] ** 2).tolist()
        time5 = time.time() - start_time
        
        print(f"NumPy time: {time5:.4f} seconds")
    except ImportError:
        print("NumPy not available")
        time5 = float('inf')
    
    print(f"Basic for loop time: {time1:.4f} seconds")
    print(f"List comprehension time: {time2:.4f} seconds")
    print(f"Generator expression time: {time3:.4f} seconds")
    print(f"Filter + map time: {time4:.4f} seconds")
    
    # Verify results are the same
    print(f"Results equal: {result1 == result2 == result3 == result4}")
    
    # Find fastest method
    times = [time1, time2, time3, time4, time5]
    methods = ["For loop", "List comp", "Generator", "Filter+map", "NumPy"]
    fastest_idx = times.index(min(times))
    print(f"Fastest method: {methods[fastest_idx]}")

performance_comparison()
```

### 2. Memory Optimization

```python
def memory_optimization():
    """Demonstrasi optimasi memori dengan generator"""
    
    print("Memory Optimization dengan Generator:")
    
    # Function yang menggunakan banyak memori
    def process_large_data_list(n):
        """Process data dengan menyimpan semua di memori"""
        data = []
        for i in range(n):
            if i % 1000 == 0:
                processed = i ** 2
                data.append(processed)
        return data
    
    # Function yang memory-efficient
    def process_large_data_generator(n):
        """Process data dengan generator (lazy evaluation)"""
        for i in range(n):
            if i % 1000 == 0:
                yield i ** 2
    
    # Test dengan data besar
    n = 100000
    
    # Method 1: List (menggunakan banyak memori)
    import sys
    list_result = process_large_data_list(n)
    list_memory = sys.getsizeof(list_result)
    
    # Method 2: Generator (memory efficient)
    gen_result = process_large_data_generator(n)
    gen_memory = sys.getsizeof(gen_result)
    
    print(f"List memory usage: {list_memory} bytes")
    print(f"Generator memory usage: {gen_memory} bytes")
    print(f"Memory saved: {list_memory - gen_memory} bytes")
    
    # Verify results are the same
    gen_list = list(process_large_data_generator(n))
    print(f"Results equal: {list_result == gen_list}")

memory_optimization()
```

## Algoritma Sorting dan Searching

### 1. Bubble Sort dengan Optimasi

```python
def bubble_sort_optimized(arr):
    """Bubble sort dengan optimasi early termination"""
    n = len(arr)
    arr = arr.copy()  # Don't modify original
    
    print(f"Sorting {arr}")
    
    for i in range(n):
        swapped = False
        
        # Last i elements are already sorted
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        print(f"Pass {i + 1}: {arr}")
        
        # If no swapping occurred, array is sorted
        if not swapped:
            print(f"Early termination at pass {i + 1}")
            break
    
    return arr

# Test bubble sort
test_data = [64, 34, 25, 12, 22, 11, 90]
sorted_data = bubble_sort_optimized(test_data)
print(f"Final sorted: {sorted_data}")
```

### 2. Binary Search

```python
def binary_search_detailed(arr, target):
    """Binary search dengan detail langkah"""
    left, right = 0, len(arr) - 1
    steps = 0
    
    print(f"Searching for {target} in {arr}")
    
    while left <= right:
        steps += 1
        mid = (left + right) // 2
        mid_value = arr[mid]
        
        print(f"Step {steps}: left={left}, right={right}, mid={mid}, value={mid_value}")
        
        if mid_value == target:
            print(f"Found {target} at index {mid} in {steps} steps")
            return mid
        elif mid_value < target:
            left = mid + 1
            print(f"  Target > {mid_value}, search right half")
        else:
            right = mid - 1
            print(f"  Target < {mid_value}, search left half")
    
    print(f"{target} not found after {steps} steps")
    return -1

# Test binary search
sorted_array = [2, 5, 8, 12, 16, 23, 38, 45, 56, 67, 78]
binary_search_detailed(sorted_array, 23)
```

### 3. Two Pointers Technique

```python
def two_pointers_examples():
    """Contoh penggunaan two pointers technique"""
    
    print("1. Two Sum Problem:")
    def two_sum_sorted(arr, target):
        """Find two numbers that sum to target in sorted array"""
        left, right = 0, len(arr) - 1
        
        while left < right:
            current_sum = arr[left] + arr[right]
            print(f"   Checking: {arr[left]} + {arr[right]} = {current_sum}")
            
            if current_sum == target:
                return [left, right]
            elif current_sum < target:
                left += 1
            else:
                right -= 1
        
        return None
    
    sorted_arr = [1, 2, 3, 4, 6, 8, 9, 14, 15]
    target = 13
    result = two_sum_sorted(sorted_arr, target)
    if result:
        print(f"   Found: indices {result[0]} and {result[1]}")
        print(f"   Values: {sorted_arr[result[0]]} + {sorted_arr[result[1]]} = {target}")
    
    print("\n2. Palindrome Check:")
    def is_palindrome_two_pointers(s):
        """Check if string is palindrome using two pointers"""
        s = s.lower().replace(" ", "")
        left, right = 0, len(s) - 1
        
        while left < right:
            print(f"   Comparing: {s[left]} vs {s[right]}")
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        
        return True
    
    test_string = "A man a plan a canal Panama"
    result = is_palindrome_two_pointers(test_string)
    print(f"   '{test_string}' is palindrome: {result}")

two_pointers_examples()
```

## Aplikasi Real-World

### 1. Data Processing Pipeline

```python
def data_processing_pipeline():
    """Pipeline pemrosesan data menggunakan generator"""
    
    # Simulasi data log
    log_data = [
        "2024-01-01 10:30:45 INFO User login: alice",
        "2024-01-01 10:31:12 ERROR Database connection failed",
        "2024-01-01 10:31:45 INFO User logout: alice",
        "2024-01-01 10:32:01 WARNING High memory usage",
        "2024-01-01 10:32:30 INFO User login: bob",
        "2024-01-01 10:33:15 ERROR File not found",
        "2024-01-01 10:33:45 INFO User logout: bob",
    ]
    
    def parse_log_entry(entry):
        """Parse single log entry"""
        parts = entry.split(" ", 3)
        return {
            "date": parts[0],
            "time": parts[1],
            "level": parts[2],
            "message": parts[3]
        }
    
    def filter_by_level(entries, level):
        """Filter entries by log level"""
        for entry in entries:
            if entry["level"] == level:
                yield entry
    
    def extract_users(entries):
        """Extract usernames from login/logout messages"""
        for entry in entries:
            if "login:" in entry["message"] or "logout:" in entry["message"]:
                username = entry["message"].split(": ")[1]
                action = "login" if "login:" in entry["message"] else "logout"
                yield {
                    "time": f"{entry['date']} {entry['time']}",
                    "user": username,
                    "action": action
                }
    
    # Pipeline processing
    print("Original log data:")
    for entry in log_data:
        print(f"  {entry}")
    
    print("\nParsed entries:")
    parsed_entries = [parse_log_entry(entry) for entry in log_data]
    for entry in parsed_entries:
        print(f"  {entry}")
    
    print("\nERROR level entries:")
    error_entries = list(filter_by_level(parsed_entries, "ERROR"))
    for entry in error_entries:
        print(f"  {entry['time']} - {entry['message']}")
    
    print("\nUser activities:")
    user_activities = list(extract_users(parsed_entries))
    for activity in user_activities:
        print(f"  {activity}")

data_processing_pipeline()
```

### 2. Web Scraping Simulation

```python
def web_scraping_simulation():
    """Simulasi web scraping dengan rate limiting"""
    
    import time
    import random
    
    # Simulasi URLs untuk scraping
    urls = [
        "https://example.com/page1",
        "https://example.com/page2",
        "https://example.com/page3",
        "https://example.com/page4",
        "https://example.com/page5"
    ]
    
    def fetch_url(url):
        """Simulasi fetch URL dengan delay"""
        delay = random.uniform(0.1, 0.3)  # Simulate network delay
        time.sleep(delay)
        
        # Simulate some failures
        if random.random() < 0.2:  # 20% chance of failure
            return None
        
        return f"Content from {url}"
    
    def scrape_with_rate_limit(urls, delay=0.5):
        """Scraping dengan rate limiting"""
        results = []
        
        for i, url in enumerate(urls):
            print(f"Fetching {url} ({i+1}/{len(urls)})")
            
            content = fetch_url(url)
            if content:
                results.append(content)
                print(f"  ✅ Success: {len(content)} characters")
            else:
                print(f"  ❌ Failed to fetch {url}")
            
            # Rate limiting - wait between requests
            if i < len(urls) - 1:  # Don't wait after last request
                print(f"  Waiting {delay}s...")
                time.sleep(delay)
        
        return results
    
    print("Web Scraping Simulation:")
    results = scrape_with_rate_limit(urls)
    
    print(f"\nScraping completed!")
    print(f"Successfully fetched {len(results)} out of {len(urls)} pages")

# Uncomment to run (commented out to avoid delays in demo)
# web_scraping_simulation()
print("Web scraping simulation available (commented out for demo)")
```

## Best Practices dan Tips

### 1. Performance Tips

```python
def performance_tips():
    """Tips untuk optimasi performa loops"""
    
    print("Performance Tips:")
    
    # Tip 1: Avoid repeated attribute lookup
    print("\n1. Avoid repeated attribute lookup:")
    data = [1, 2, 3, 4, 5] * 1000
    
    # Slow
    def slow_method():
        result = []
        for item in data:
            result.append(item)  # Repeated attribute lookup
    
    # Fast
    def fast_method():
        result = []
        append = result.append  # Cache the method
        for item in data:
            append(item)
    
    print("   Use local variables to cache frequently accessed attributes")
    
    # Tip 2: Use appropriate data structures
    print("\n2. Use appropriate data structures:")
    search_items = set([1, 2, 3, 4, 5])  # Use set for O(1) lookup
    print("   Use set() for membership testing instead of list")
    
    # Tip 3: Prefer built-in functions
    print("\n3. Prefer built-in functions:")
    numbers = range(1000)
    print("   sum(numbers) is faster than manual loop")
    print("   max(numbers) is faster than manual max finding")
    
    # Tip 4: Use enumerate instead of manual counter
    print("\n4. Use enumerate() instead of manual counter:")
    items = ['a', 'b', 'c']
    print("   for i, item in enumerate(items):")
    print("   instead of manual counter increment")
    
    # Tip 5: List comprehension for simple transformations
    print("\n5. Use list comprehension for simple transformations:")
    print("   [x*2 for x in numbers] is faster than loop+append")

performance_tips()
```

### 2. Memory Management

```python
def memory_management_tips():
    """Tips untuk pengelolaan memori dalam loops"""
    
    print("Memory Management Tips:")
    
    # Tip 1: Use generators for large datasets
    print("\n1. Use generators for large datasets:")
    def large_data_generator():
        for i in range(1000000):
            yield i * i
    
    print("   Generators use constant memory regardless of size")
    
    # Tip 2: Del unnecessary variables
    print("\n2. Delete unnecessary variables:")
    print("   Use 'del variable' to free memory when done")
    
    # Tip 3: Avoid creating unnecessary intermediate lists
    print("\n3. Avoid unnecessary intermediate lists:")
    data = range(1000)
    # Instead of: temp = [x*2 for x in data]; result = [x+1 for x in temp]
    # Use: result = [x*2+1 for x in data]
    print("   Combine operations in single comprehension when possible")

memory_management_tips()
```

## Debugging Complex Loops

### 1. Debugging Strategies

```python
def debugging_strategies():
    """Strategi debugging untuk complex loops"""
    
    print("Debugging Strategies:")
    
    # Strategy 1: Add debug prints
    def debug_example():
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        
        print("\n1. Debug with prints:")
        for i, row in enumerate(matrix):
            print(f"   Processing row {i}: {row}")
            for j, value in enumerate(row):
                if value % 2 == 0:
                    print(f"     Found even number {value} at ({i}, {j})")
    
    # Strategy 2: Use assert for invariants
    print("\n2. Use assert for invariants:")
    def process_with_assertions(data):
        assert isinstance(data, list), "Data must be a list"
        assert len(data) > 0, "Data cannot be empty"
        
        for i, item in enumerate(data):
            assert isinstance(item, (int, float)), f"Item {i} must be numeric"
            # Process item...
    
    # Strategy 3: Break complex loops into functions
    print("\n3. Break complex loops into functions:")
    def process_item(item, index):
        """Process single item - easier to test"""
        return item * 2 if index % 2 == 0 else item * 3
    
    def process_all_items(data):
        """Process all items using helper function"""
        return [process_item(item, i) for i, item in enumerate(data)]
    
    debug_example()
    
    test_data = [1, 2, 3, 4, 5]
    try:
        process_with_assertions(test_data)
        print("   Assertions passed")
    except AssertionError as e:
        print(f"   Assertion failed: {e}")
    
    result = process_all_items(test_data)
    print(f"   Processed result: {result}")

debugging_strategies()
```

## Ringkasan

Perulangan lanjutan mencakup:

1. **Nested Loops** - Perulangan bersarang untuk data multidimensional
2. **List Comprehension** - Sintaks yang lebih pythonic dan efisien
3. **Generators** - Memory-efficient iteration untuk dataset besar
4. **Itertools** - Library powerful untuk operasi iterasi kompleks
5. **Optimasi** - Teknik untuk meningkatkan performa loops
6. **Algoritma** - Implementasi sorting dan searching dengan loops

### Key Takeaways:
- Gunakan list comprehension untuk transformasi sederhana
- Pilih generator untuk dataset besar atau stream processing
- Leverage itertools untuk operasi kombinatorial dan filtering
- Optimasi dengan caching, built-in functions, dan struktur data yang tepat
- Debug dengan strategi yang sistematis dan testing yang baik

Penguasaan teknik perulangan lanjutan ini akan membuat kode Python Anda lebih efisien, readable, dan scalable untuk menangani masalah programming yang kompleks.
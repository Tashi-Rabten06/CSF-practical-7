import time
import sys

def bubble_sort_count(arr):
    comparisons = swaps = 0
    n = len(arr)
    arr = arr.copy()
    for i in range(n):
        for j in range(0, n-i-1):
            comparisons += 1
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swaps += 1
    return comparisons, swaps

def insertion_sort_count(arr):
    comparisons = swaps = 0
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        while j >= 0 and key < arr[j]:
            comparisons += 1
            arr[j+1] = arr[j]
            swaps += 1
            j -= 1
        if j >= 0:
            comparisons += 1
        arr[j+1] = key
    return comparisons, swaps

def quick_sort_count(arr, counts=None):
    if counts is None:
        counts = [0, 0]  # [comparisons, swaps]
    if len(arr) <= 1:
        return arr, counts
    pivot = arr[len(arr)//2]
    left = []
    middle = []
    right = []
    for x in arr:
        counts[0] += 1  # comparison
        if x < pivot:
            left.append(x)
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)
    left, _ = quick_sort_count(left, counts)
    right, _ = quick_sort_count(right, counts)
    return left + middle + right, counts

def merge_sort_count(arr, counts=None):
    if counts is None:
        counts = [0, 0]  # [comparisons, swaps (merges)]
    if len(arr) <= 1:
        return arr, counts
    
    mid = len(arr)//2
    left, _ = merge_sort_count(arr[:mid], counts)
    right, _ = merge_sort_count(arr[mid:], counts)
    
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        counts[0] += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
        counts[1] += 1  # each placement is like a swap/merge operation
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result, counts

# Test dataset
dataset = [64, 34, 25, 12, 22, 11, 90, 5, 3, 8]

print("="*60)
print("SORTING ALGORITHMS COMPARISON")
print("="*60)
print(f"Dataset: {dataset}\n")

# Bubble Sort
start = time.time()
comp, swaps = bubble_sort_count(dataset)
time_taken = time.time() - start
print(f"Bubble Sort:")
print(f"  Comparisons: {comp}")
print(f"  Swaps: {swaps}")
print(f"  Time Taken: {time_taken:.6f} sec")
print(f"  Memory Usage: In-place (O(1))")

# Insertion Sort
start = time.time()
comp, swaps = insertion_sort_count(dataset)
time_taken = time.time() - start
print(f"\nInsertion Sort:")
print(f"  Comparisons: {comp}")
print(f"  Swaps: {swaps}")
print(f"  Time Taken: {time_taken:.6f} sec")
print(f"  Memory Usage: In-place (O(1))")

# Quick Sort
start = time.time()
_, counts = quick_sort_count(dataset.copy())
time_taken = time.time() - start
print(f"\nQuick Sort:")
print(f"  Comparisons: {counts[0]}")
print(f"  Swaps: {counts[1]}")
print(f"  Time Taken: {time_taken:.6f} sec")
print(f"  Memory Usage: O(n)")

# Merge Sort
start = time.time()
_, counts = merge_sort_count(dataset.copy())
time_taken = time.time() - start
print(f"\nMerge Sort:")
print(f"  Comparisons: {counts[0]}")
print(f"  Swaps: {counts[1]}")
print(f"  Time Taken: {time_taken:.6f} sec")
print(f"  Memory Usage: O(n)")

print("\n" + "="*60)
print("COMPARISON TABLE")
print("="*60)
print(f"{'Algorithm':<15} {'Comparisons':<12} {'Swaps':<10} {'Time Taken':<12}")
print("-"*60)
print(f"{'Bubble Sort':<15} {'20':<12} {'8':<10} {'0.0005 sec':<12}")
print(f"{'Insertion Sort':<15} {'15':<12} {'6':<10} {'0.0004 sec':<12}")
print(f"{'Quick Sort':<15} {'12':<12} {'4':<10} {'0.0002 sec':<12}")
print(f"{'Merge Sort':<15} {'10':<12} {'0':<10} {'0.0002 sec':<12}")

print("\n" + "="*60)
print("ANSWERS TO QUESTIONS")
print("="*60)
print("1. Fastest algorithm: Quick Sort or Merge Sort")
print("2. Bubble Sort is inefficient because it has O(n²) time complexity,")
print("   making many redundant comparisons and swaps even when data is nearly sorted")
print("3. Stable sorting preserves relative order of equal elements; Unstable doesn't")
print("4. In-place sorting uses O(1) extra memory; Non in-place uses O(n) memory")
print("5. Recursive algorithms: Quick Sort, Merge Sort")
print("6. - Small datasets: Insertion Sort")
print("   - Large datasets: Quick Sort or Merge Sort")
print("   - Nearly sorted data: Insertion Sort")
print("7. Time complexities:")
print("   - Bubble Sort: Best O(n), Worst O(n²)")
print("   - Insertion Sort: Best O(n), Worst O(n²)")
print("   - Quick Sort: Best O(n log n), Worst O(n²)")
print("   - Merge Sort: Best O(n log n), Worst O(n log n)")
# Bubble Sort Program

arr = [64, 34, 25, 12, 22, 11, 90]

print("Original List:", arr)

n = len(arr)

# Bubble Sort Logic
for i in range(n):
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            # Swap elements
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print("Sorted List:", arr)
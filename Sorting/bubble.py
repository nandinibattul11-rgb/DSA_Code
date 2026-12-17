def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                temp = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = temp

    return arr


arr = [5, 3, 8, 2, 1]

print("Original Array:", arr)
print("Sorted Array:", bubble_sort(arr))
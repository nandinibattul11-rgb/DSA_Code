def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i+1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        temp = arr[i]
        arr[i] = arr[min_index]
        arr[min_index] = temp

    return arr


arr = [25, 13, 48, 29, 66]

print("Original Array:", arr)
print("Sorted Array:", selection_sort(arr))
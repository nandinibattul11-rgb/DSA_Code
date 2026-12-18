def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    p = arr[0]

    left = []
    right = []

    for i in arr[1:]:
        if i < p:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left) + [p] + quick_sort(right)


arr = [5, 3, 8, 2, 1]

print("Original Array:", arr)
print("Sorted Array:", quick_sort(arr))
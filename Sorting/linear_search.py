def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i

    return -1


arr = [70, 60, 20, 10, 50]

key = 60

result = linear_search(arr, key)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")
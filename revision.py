def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        # Find the index of the smallest element in the remaining list
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        # Swap the found minimum element with the current position
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr
print(selection_sort([10,3,4,9,18,30]))
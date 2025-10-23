# insertion_sort.py
# Insertion Sort in Monotonically Decreasing Order

def insertion_sort_desc(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

if __name__ == "__main__":
    arr = [12, 4, 56, 17, 8, 99, 5]
    print("Original array:", arr)
    print("Sorted array (decreasing order):", insertion_sort_desc(arr))

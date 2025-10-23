# insertion_sort.py
# Insertion Sort Algorithm in Monotonically Decreasing Order
# MSCS532 Assignment 1

def insertion_sort_desc(arr):
    """Sort the array in decreasing order using insertion sort."""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Move elements smaller than key one position ahead
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


if __name__ == "__main__":
    print("=== Insertion Sort (Decreasing Order) ===")
    
    # Ask user how many elements
    n = int(input("Enter how many numbers you want to sort: "))
    
    # Dynamically take input numbers
    arr = []
    for i in range(n):
        val = int(input(f"Enter number {i + 1}: "))
        arr.append(val)
    
    print("\nOriginal array:", arr)
    sorted_arr = insertion_sort_desc(arr)
    print("Sorted array (decreasing order):", sorted_arr)
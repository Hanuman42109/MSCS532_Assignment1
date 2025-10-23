# MSCS532 Assignment 1

## 🧩 Project Overview
This project implements the **Insertion Sort algorithm** in **monotonically decreasing order** using Python.  
It was developed as part of **MSCS532 – Introduction to Algorithms** to demonstrate understanding of sorting algorithms and version control practices.

The algorithm sorts user-input numbers in *descending order* (largest to smallest) using the classic insertion sort method.

---

## 🧠 Algorithm Description
Insertion Sort works by building a sorted portion of the array one element at a time.  
Each new element is compared with the elements before it and inserted into its correct position.

For **monotonically decreasing order**, the comparison condition is reversed from the standard (ascending) version:

```
while j >= 0 and arr[j] < key:
    arr[j + 1] = arr[j]
    j -= 1
```

---

## 💻 How to Run the Program

### 1. Clone this repository
```bash
git clone https://github.com/<your-username>/MSCS532_Assignment1.git
cd MSCS532_Assignment1
```

### 2. Run the Python program
```bash
python insertion_sort.py
```

### 3. Sample Output
```
=== Insertion Sort (Decreasing Order) ===
Enter how many numbers you want to sort: 5
Enter number 1: 12
Enter number 2: 45
Enter number 3: 7
Enter number 4: 89
Enter number 5: 23

Original array: [12, 45, 7, 89, 23]
Sorted array (decreasing order): [89, 45, 23, 12, 7]
```

---
# bubble_sort.py

This program reads an integer `n` followed by `n` integers from standard input, sorts them in ascending order using an optimized bubble sort, and prints the result.

**Input:**  
- An integer `n` specifying the number of elements.  
- `n` lines, each containing one integer.

**Processing:**  
- The values are stored in a list.  
- A bubble sort iterates through the list, swapping adjacent elements when they are out of order.  
- Every swap increments a counter.  
- After each pass, if no swaps occurred, the loop terminates early (the list is already sorted).

**Output:**  
- The sorted list, printed space‑separated on one line.  
- The total number of swaps performed, printed on the next line as `Swaps: <count>`.
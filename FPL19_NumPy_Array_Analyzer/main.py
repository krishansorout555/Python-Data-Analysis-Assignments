
import numpy as np

# Read number of elements
n = int(input())

# Read integer elements
numbers = list(map(int, input().split()))

# Create NumPy array
arr = np.array(numbers)

# Display maximum and minimum
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# Display mean with 2 decimal places
print("Mean:", format(np.mean(arr), ".2f"))

# Display elements at indices 1, 3, 5, ...
print("Odd Index Elements:", arr[1::2])

# Add 5 to every element
result = arr + 5

print("Array after adding 5:", result)

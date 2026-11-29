import numpy as np

# Read number of elements
n = int(input())

# Read integers
numbers = list(map(int, input().split()))

# Create NumPy array
arr = np.array(numbers)

# Display maximum, minimum and mean
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", np.mean(arr))

# Display elements at indices 1, 3 and 5 using slicing
print("Elements at indices 1, 3, 5:", arr[1:6:2])

# Add 5 to every element
new_arr = arr + 5
print("Array after adding 5:", new_arr)

# Display mean with exactly two decimal places
print("Mean (2 decimal places): {:.2f}".format(np.mean(arr)))
# Add 5 to every element
new_arr = arr + 5
print("Array after adding 5:", new_arr)

# Display mean with exactly two decimal places
print("Mean (2 decimal places): {:.2f}".format(np.mean(arr)))
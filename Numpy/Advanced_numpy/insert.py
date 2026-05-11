import numpy as np

arr = np.array([10,20,30,40,50])
print(arr)

new_array = np.insert(arr, 2, 100)  #np.insert(arrayName, index, value)
print(new_array)
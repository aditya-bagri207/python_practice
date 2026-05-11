# converting datatype

import numpy as np

arr = np.array([1.2, 2.3, 3.4])
print(arr.dtype)

int_arr = arr.astype(int)

print(int_arr)
print(int_arr.dtype)
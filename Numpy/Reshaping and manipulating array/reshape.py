# convert 1d array in 2d array
import numpy as np

arr = np.array([1,2,3,4,5,4])

array_reshape = arr.reshape(2,3)  #reshaping does not create a copy it change in actual array
print(array_reshape)

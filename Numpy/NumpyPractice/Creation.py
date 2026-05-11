#creating array fron python list


import numpy as np
arr = np.array([1,2,3,4,5])  # it use when we have already a list this convert list into array 
print(arr)


# with default value

import numpy as np
Zeroes_array = np.zeros(3)
print(Zeroes_array)


#ones fun in numpy

import numpy as np
ones_array = np.ones((2,2))
print(ones_array)


# full fn it use when if we not fill with zero or one we fill a spesific value so we can use full fn 

import numpy as np
filled_array = np.full((2,2),7)
print(filled_array)


#creating sequence of numbers in numpy
#arange(start,stop,step)

import numpy as np
arr = np.arange(1,10,2)
print(arr)



#creating identity matrix
#eye(size)
import numpy as np
identity_matrix = np.eye(4)
print(identity_matrix)

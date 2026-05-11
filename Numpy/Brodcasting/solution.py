import numpy as np

prices = np.array([100,200,300,434,3433,242,24,23,2242,34,23,4432,3324,224,234,3234,224,24,23,432,4234,23,42,234])

discount = 10

discount_prices = prices - (prices * discount/100)

print(discount_prices)
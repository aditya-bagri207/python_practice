prices = [100,200,300]

discount = 10 

final_price = []

for i in prices:
    discount_price = i - (i * discount/100)

    final_price.append(discount_price)

print(final_price)



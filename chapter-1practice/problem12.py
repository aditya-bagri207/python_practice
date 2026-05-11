listl1 = [1,2,87,4,5]

max_element = max(listl1)

print(max_element)


# without max fn
listl2 = [2,3,4,4,5,778,6]

max_num =  listl2[0]

for num in listl2:
    if num>max_num:
        max_num = num

print(max_num)


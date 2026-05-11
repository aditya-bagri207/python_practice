list = [1,2,3,4,5]
key = int(input("enter a number which you find in the list: "))

for i in list:
    if i==key:
        print("key found in list")
    else:
        print("not found")    
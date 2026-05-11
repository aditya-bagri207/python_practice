# List of elements
lst = [10, 20, 30, 40, 50]

# Element to search
x = int(input("Enter element to search: "))

found = False

for i in lst:
    if i == x:
        found = True
        break

if found:
    print("Element found")
else:
    print("Element not found")
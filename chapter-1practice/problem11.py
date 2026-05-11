#lab=3

# Python program to print square of numbers from one to ten
i=1
while(i<11):
    print(i**2)
    i+=1




even_num = []

for i in range(1, 101):
    if(i%2==0):
        even_num.append(i)

print(even_num)



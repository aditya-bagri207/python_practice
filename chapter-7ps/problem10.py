#Write a python function which converts inches to cms.

def inches_to_cm(inches):
    return inches * 2.54

n = int(input("enter a number which convert into  cms: "))

a = inches_to_cm(n)
print(f"The corresponding of inches in cm is: {a}")
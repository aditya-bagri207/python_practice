#lab 2

#Example1: Python program to check whether a no is odd or even
"""
n1 = int(input("enter the number: "))
if(n1%2==0):
   print("n1 is even")
else:
 print("n1 is odd")

"""


#Example2: Python program to find greatest out of three numbers

"""n1 = int(input("enter the n1 number: "))
n2 = int(input("enter the n2 number: "))
n3 = int(input("enter the n3 number: "))

if(n1>n2 and n1>n3):
    print("n1 is greater than n2 and n3")
elif(n2>n1 and n2>n3):
    print("n2 is greater then n1 and n3")
else:
    print("n3 is greater then n1 and n2")"""


#Example3: Python program to print grade of a student according to marks

"""marks = float(input("enter your marks: "))

if(marks>=90):
    print("you got a grade")
elif(marks>=85 and marks<90):
    print("you got b grade")
elif(marks>=75 and marks<80):
    print("you got c grade")
elif(marks>=65 and marks<70):
    print("you got d grade")
elif(marks>=40 and marks<=50):
    print("you got e grade")
else:
    print("you are fail!")"""


  #  Write Python program to check whether an inputed character is vowel, consonant,or number.

"""ch = input("enter a character")

if ch.isdigit():
    print("it is a number")
elif ch.isalpha():
     if ch.lower() in ['a', 'e', 'i', 'o', 'u']:
        print("It is a vowel")
     else:
        print("It is a consonant") 
else:
    print("it is a special character")     """      
    
#Write Python program to check whether a year is leap year or not.

"""year = int(input("Enter a year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")"""


#write program in python to implement a basic calculator

"""a = int(input("enter the first number: "))
op = input("enter the operator (+,-,/,*)")
b = int(input("enter the second number: "))

if(op=="+"):
    print("result:",a+b)
elif(op=="-"):
    print("result:",a-b)
elif(op=="*"):
    print("result:",a*b)
elif(op=="/"):
    if(b!=0):
        print("result:",a/b)
else:
    print("Error: Divisible by zero") """       









          



    
#recursion factorial

def Factorial(n):

    if(n==1 or n==0):
        return 1

    return n * Factorial(n-1)

n = int(input("enter the number: "))

#print(f"The factorial of the number is: {Factorial(n)}")

a = Factorial(n)
print(f"The factorial of this number is: {a}")


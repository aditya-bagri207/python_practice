"""Write a program which finds out whether a given name is present in a list or not."""

list = ["aditya", "rohan", "jaspreet","priya"]

name = input("enter your name: ")

if(name in list):
    print("name in the list")
else:
    print("name is  notpresent in the list")    
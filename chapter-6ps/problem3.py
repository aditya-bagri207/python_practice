"""Write a program to greet all the person names stored in a list 'l' and which starts
with S."""

l = ["aditya", "sachine", "shubham", "ritesh"]

for name in l:
    if(name.startswith("s")):
        print(f"hello {name}")
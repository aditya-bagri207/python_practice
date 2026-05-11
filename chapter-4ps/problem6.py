"""Create an empty dictionary. Allow 4 friends to enter their favorite language as
value and use key as their names. Assume that the names are unique."""

d = {}

name = input("enter your name: ")
language = input("enter the lang: ")
d.update({name : language})

name = input("enter your name: ")
language = input("enter the lang: ")
d.update({name : language})

name = input("enter your name: ")
language = input("enter the lang: ")
d.update({name : language})

name = input("enter your name: ")
language = input("enter the lang: ")
d.update({name : language})

print(d)
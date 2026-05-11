""""Write a class “Calculator” capable of finding square, cube and square root of a 
number."""

class calculator():
     
     def __init__(self,n):
          self.n = n
     

     def square(self):
          print(f"square of the number: {self.n*self.n}")
     def cube(self):
          print(f"square of the number: {self.n*self.n*self.n}")
     def root(self):
          print(f"square of the number: {self.n**0.5}")


a = calculator(4)
a.square()
a.cube()
a.root()



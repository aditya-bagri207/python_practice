"""Create a class “Programmer” for storing information of few programmers 
working at Microsoft"""

class programmer():
    
    company = "Microsoft"

    def __init__(self, name, salary, pincode):

        self.name = name
        self.salary = salary
        self.pincode = pincode

p = programmer("Aditya",1500000, 333031)
print(p.name, p.salary, p.pincode)

r = programmer("Rohan",1500000, 333031)
print(r.name, r.salary, r.pincode)



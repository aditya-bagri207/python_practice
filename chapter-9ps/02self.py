class Employee:

    language = "python"
    salary = 1400000

    def get_info(self):
        print(f" The language is {self.language}. The salary is {self.salary}")



Aditya = Employee()

Aditya.name = "Aditya bagri"
Aditya.salary =  '50k'           #instance attributes its prferrance more than class attributes
#print(Aditya.name, Aditya.language, Aditya.salary)

Aditya.get_info()

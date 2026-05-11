class Employee:

    language = "python"
    salary = 1400000

    def __init__(self, name,salary,language):
        print("EMPLOYEE INFORMATION")
        self.name = name
        self.salary = salary
        self.language = language



Aditya = Employee("Aditya", 120000, "python")

print(Aditya.name, Aditya.salary, Aditya.language)
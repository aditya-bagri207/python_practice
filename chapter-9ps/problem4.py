class Human():

    def __init__(self):
        print(" i an human!")

class student(Human):

    def __init__(self):
        print("i am student! ")  


class boy(student):
    super().__init__()
    def __init__(self):
        print("i am boy! ")  
   

a = boy()

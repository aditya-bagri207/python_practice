"""Write a program to find out whether a student has passed or failed if it requires a
total of 40% and at least 33% in each subject to pass. Assume 3 subjects and
take marks as an input from the user."""

marks1 = int(input("enter marks m1: "))
marks2 = int(input("enter marks m2: "))
marks3 = int(input("enter marks m3: "))

Total_percentage = (100*(marks1 + marks2 + marks3))/300

if(Total_percentage>=40 and marks1>=34 and marks2>=34 and marks3>=34):
    print("you are passed", Total_percentage)

else:
    print("sorry, you are fail try next time! ", Total_percentage)    
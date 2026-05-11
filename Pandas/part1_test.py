#Q1create data frame
import pandas as pd

data = {
    "name" : ['aditya','mohit','rohit'],
    "age"  : [20,21,22],
    "city" : ['jaipur','delhi','mumbai']
}

df = pd.DataFrame(data)
print(df)

#Q2read csv file
# df = pd.read_csv(r"here enter the file path")

#Q3 excel file save
##df.to_excel("student.xlsx",index = False)

#Q4 only print the name column
filter = df['name']
print(filter)

#Q5 print first two rows of column
filtered = df[df['age']<=21]
print(filtered)


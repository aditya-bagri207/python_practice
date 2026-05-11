import pandas as pd

data = {
    "Name" : ['ram','shaym','mohan','rahul','pinku','sahil','rakesh','Aditya'],
    "Age"  : [17,18,19,16,14,15,54,20],
    "Salary": [50000,70000,54400,45000,39000,20000,24322,70000],
    "Performance_score" : [1,2,34,5,6,77,89,90]
}

df = pd.DataFrame(data)
print(df)

print("single column return series")
name = df['Name']
print(name)

#selectimg multiple column 

subset = df[['Name','Age']]
print(subset)
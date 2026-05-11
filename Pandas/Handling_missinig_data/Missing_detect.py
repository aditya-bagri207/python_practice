import pandas as pd

data = {
    "Name" : ['ram',None,'mohan','rahul','pinku','sahil','rakesh','Aditya'],
    "Age"  : [17,None,19,16,14,15,54,20],
    "Salary": [50000,None,54400,45000,39000,20000,24322,70000],
    "Performance_score" : [1,None,34,5,6,77,89,90]
}

df = pd.DataFrame(data)
print(df)

print(df.isnull())   # where it return true it means data is null otherwise false means data is present
print(df.isnull().sum())
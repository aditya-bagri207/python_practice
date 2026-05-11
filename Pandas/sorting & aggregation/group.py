import pandas as pd

data = {
    "Name" : ['ram','shaym','mohan','rahul','pinku','sahil','rakesh','Aditya'],
    "Age"  : [17,18,19,16,14,15,14,20],
    "Salary": [50000,70000,54400,45000,39000,20000,24322,70000],
    
}

df = pd.DataFrame(data)
grouped = df.groupby("Age")["Salary"].sum()
print(grouped)


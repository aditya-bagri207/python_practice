import pandas as pd

data = {
    "name" : ['aditya','mohan','sohan'],
    "age" : [28,34,22],
    "salary" : [10000,20000,30000]
}

df  = pd.DataFrame(data)
df.sort_values(by = ["age","salary"], ascending=[False,False], inplace=True)
print("After sorting")
print(df) 
import pandas as pd

data = {
    "name": ['aditya','mohit','rohit'],
    "marks":[90,None,40]
}

df = pd.DataFrame(data)
print(df)

#Q2 fill missing value with zero
df.fillna(0,inplace=True)
print("after filling 0 at the place of none")
print(df)
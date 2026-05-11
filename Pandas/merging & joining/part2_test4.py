import pandas as pd

data = {
    "name": ['aditya','mohit','aditya'],
    "age": [20,21,20]
}



df = pd.DataFrame(data)
print(df)

#Q5 remove duplicate 
new_df = df.drop_duplicates()
print(new_df)
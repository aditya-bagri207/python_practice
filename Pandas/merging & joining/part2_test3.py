import pandas as pd

data = {
    "city": ['jaipur','delhi','jaipur','delhi'],
    "sales": [100,200,300,400]
}



df = pd.DataFrame(data)
print(df)


#Q4 find sales acc to city
grouped = df.groupby("city")["sales"].sum()
print(grouped)
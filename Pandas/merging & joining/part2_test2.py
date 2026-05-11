import pandas as pd

data = {
    "product" : ['laptop','mouse','keyboard'],
    "price" : [50000,500,1500]

}

df = pd.DataFrame(data)
print(df)

#Q3 sorting high price too low price
df.sort_values(by = "price",ascending=False, inplace=True)
print(df)
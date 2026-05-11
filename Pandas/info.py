import pandas as pd

data = {
    "name" : ["aditya","mohit","ronit"],
    "age" : [29,33,65],
    "city" : ["pilani","chirawa","nawalghar"]

}

df = pd.DataFrame(data)
print(df.info())




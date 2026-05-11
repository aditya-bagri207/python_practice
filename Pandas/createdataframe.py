import pandas as pd;

data = {
    "name" : ["aditya","mohit","ronit"],
    "age" : [29,33,65],
    "city" : ["pilani","chirawa","nawalghar"]

}

df = pd.DataFrame(data)
print(df)

#df.to_csv("output_csv", index = False)
#df.to_excel("output.xlsx",index = False)
df.to_json("output.json",index = False)

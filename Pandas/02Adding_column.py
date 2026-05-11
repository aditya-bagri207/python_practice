import pandas as pd

data = {
    "Name" : ['ram','shaym','mohan','rahul','pinku','sahil','rakesh','Aditya'],
    "Age"  : [17,18,19,16,14,15,54,20],
    "Salary": [50000,70000,54400,45000,39000,20000,24322,70000],
    "Performance_score" : [1,2,34,5,6,77,89,90]
}

df = pd.DataFrame(data)
print(df)

df['bounus']  = [100,100,100,100,100,100,100,100]  # method add the column at the last 
print(df)


df.insert(0,"Employee Id",[10,20,30,40,50,60,70,80])  #it use when we add the column at specific 
print(df)
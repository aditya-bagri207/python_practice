import pandas as pd

data = {
    "name": ['aditya','mohit','rohit','aman'],
    "marks":[90,65,40,78]
}

df = pd.DataFrame(data)
print(df)

#Q1 print only those student whose marks greater than 70
high_marks  = df[df["marks"]>70]
print("these are those student whose marks greater then 70")
print(high_marks)
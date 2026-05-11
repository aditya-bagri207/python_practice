import pandas as pd

data = {
    "name" : ['Aditya','Mohit','Rohit',"Aman","Priya"],
    "Maths": [90,45,70,30,95],
    "Science": [85,50,65,35,92],
    "English": [88,40,60,25,90]
}

df = pd.DataFrame(data)

df.to_csv("Student.csv",index=False)

df = pd.read_csv(r"C:\Users\adity\OneDrive\Desktop\DSA\python_practice\Student.csv")
print(df)


df["Total"] = df["Maths"] + df["Science"] + df["English"]
print(df)

df["Percentage"] = (df["Total"]/300)*100
print(df)

topper = df.sort_values(by= "Percentage",ascending=False)
print("TOPPER STUDENT")
print(topper.head(1))

failed = df[df["Percentage"]<40]
print("FAILED STUDENT")
print(failed)

df.to_excel("result.xlsx",index=False)
import pandas as pd

data = {
    "Name": ["Aditya", "Mohit", "Rohit", "Aman", "Priya"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 40000, 60000, 45000, 55000]
}

df = pd.DataFrame(data)
print(df)

avg_salary = df['Salary'].mean()
print("Average Salary: ",avg_salary)

Highest_salary = df.sort_values(by = "Salary",ascending=False)
print("Highest Salary")
print(Highest_salary.head(1))


dept_wise = df.groupby("Department")["Salary"].mean()
print("\nDepartment wise Average salary")
print(dept_wise)

df["Bonus"] = df["Salary"]*0.10
print("\nData with Bonus")
print(df)

high_salary = df[df["Salary"]>50000]
print("\nEmployee with Salary >50000")
print(high_salary)

df.to_excel("employee_salary_analysis.xlsx",index = False)
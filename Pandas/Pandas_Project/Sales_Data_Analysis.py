import pandas as pd
# sales data
data = {
     "Product": ['laptop','mouse','shirt','shoes','mobile'],
     "Category": ['electronics','electronics','clothing','clothing','electronics'],
     "Sales": [50000,1000,2000,3000,40000],
     "Quantity":[2,5,4,3,1]

}
#create data frame
df = pd.DataFrame(data)

#to create csv file 
df.to_csv("Sales.csv",index=False)
print(df)

#to read csv file 
df = pd.read_csv(r"C:\Users\adity\OneDrive\Desktop\DSA\python_practice\Sales.csv")
print(df)

#create revenue column
df['Revenue'] = df['Sales']*df['Quantity']

print("data with revenue column")
print(df)

#total revenue
total_revenue = df['Revenue'].sum()

print("total revenue")
print(total_revenue)

#highest sales product
highest_sales = df.sort_values(by="Sales",ascending=False)

print("Higest sales product")
print(highest_sales.head(1))

#highest revenue product
highest_revenue = df.sort_values(by = "Revenue",ascending=False)

print("Higest revenue")
print(highest_revenue.head(1))

#category wise total revenue
category_revenue = df.groupby("Category")["Revenue"].sum()

print("Category wise revenue")
print(category_revenue)

#export to Excel file
df.to_excel("sales_result.xlsx",index=False)


import pandas as pd;


df = pd.read_json(r"C:\Users\adity\OneDrive\Desktop\DSA\python_practice\Pandas\sample_Data.json")

print("display 10 raw from starting")
print(df.head(10))      #  agr default rkhu ga kuch pass nhi kru ga too starting ki 5 row print hongi agr value pass kru ga toh utni hi raw print hongi

print("display 10 raw from ending")
print(df.head(10))





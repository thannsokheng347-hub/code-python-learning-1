import pandas as pd
file = "c:/Users/User/Downloads/Untitled spreadsheet - Sheet1.csv"

df = pd.read_csv(file)
print("===BEFORE===")
print(df)
print("\n mising value")
print("\n Duplicate row ")

df["name"] = df["name"].str.strip().str.title()
df["city"] = df["city"].str.strip().str.title()

df["gender"] = df["gender"].str.strip().str.upper().str[0]

df["age"] = pd.to_numeric(df["age"], error)

print(df)
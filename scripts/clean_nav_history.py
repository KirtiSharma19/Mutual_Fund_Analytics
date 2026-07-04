import pandas as pd
import os

input_file = "data/raw/02_nav_history.csv"
output_file = "data/processed/02_nav_cleaned_history.csv"

df  = pd.read_csv(input_file)

print("=" * 70)
print("First 5 rows: ")
print(df.head())

print("\nShape:")
print(df.shape)

print("\ncolumns:")
print(df.columns)

print("\nData type: ")
print(df.dtypes)

print("\nMissing values :")
print(df.isnull().sum())

print("\nDuplicate values :")
print(df.duplicated().sum())
print("=" * 70)

#parse date to datetime
df["date"] = pd.to_datetime(df["date"])
print(df.dtypes)

print("Parsing successfully done!")
print(df.dtypes)
print("=" * 70)

#sort by amfi_code + date
df = df.sort_values(by=["amfi_code" , "date"])
print(df.head())
print("=" * 70)

#forward-fill missing NAV for holidays/weekends
df["nav"] = df["nav"].ffill()
print(df.isnull().sum())
print("=" * 70)

#remove duplicates
df = df.drop_duplicates()
print("after duplcate removal: \nNo. of duplicates are")
print(df.duplicated().sum())
print("=" * 70)

#validate NAV > 0.
print("NAV <= 0 :", (df["nav"] <= 0).sum())
print("All NAV Positive :", (df["nav"] > 0).all()) # esme hum c++ ki trh nav ki values ko set krr rhe hai.. nav > 0 set kr rhe hee taki update hojaye

print((df["nav"] > 0).sum())# no of nav values >0
print("=" * 70)

df.to_csv(output_file,index=False)
print("Data cleaning successfully!")

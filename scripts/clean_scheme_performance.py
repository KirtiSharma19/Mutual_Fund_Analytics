import pandas as pd
import os

input_file = "data/raw/07_scheme_performance.csv"
output_file = "data/processed/07_cleaned_scheme_performance.csv"

df = pd.read_csv(input_file)

print("=" * 70)
print("First 5 rows: ")
print(df.head())

print("\nShape:")
print(df.shape)

print("\ncolumns:")
print(df.columns)

print("\nData type: ")
print(df.dtypes)
print("=" * 70)
 
#validate all return values are numeric
return_column = [
    "return_1yr_pct","return_3yr_pct" ,"return_5yr_pct"
]
for col in return_column:
    df[col] = pd.to_numeric(df[col], errors = "coerce")

print(df[return_column].isnull().sum())
print("=" * 70)

#check expense_ratio range (0.1% – 2.5%)
invalid_expense = (df["expense_ratio_pct"]<0.1)|(df["expense_ratio_pct"] > 2.5)
print(" No. of Invalid expense ratio : ")
print(invalid_expense.sum())
print("=" * 70)

#flag anomalies
df["expense_flag"] = (df["expense_ratio_pct"]>0.1)|(df["expense_ratio_pct"] < 2.5)
print(df["expense_flag"].value_counts())

print(df.shape)
df.to_csv(output_file , index= False)
print("cleaning completed successfully!")
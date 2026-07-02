import pandas as pd
import os

input_file = "data/raw/01_fund_master.csv"
output_file = "data/processed/01_fund_master_cleaned.csv"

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

# Unique values check

print("\nFund House:")
print(df["fund_house"].unique())

print("\nCategory:")
print(df["category"].unique())

print("\nSub Category:")
print(df["sub_category"].unique())

print("\nPlan:")
print(df["plan"].unique())

print("\nFund Manager:")
print(df["fund_manager"].unique())

print("\nRisk Category:")
print(df["risk_category"].unique())

print("\nSEBI Category Code:")
print(df["sebi_category_code"].unique())

print("\nBenchmark:")
print(df["benchmark"].unique())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Date conversion
df["launch_date"] = pd.to_datetime(df["launch_date"])

# Expense ratio validation
print((df["expense_ratio_pct"] < 0.1).sum())
print((df["expense_ratio_pct"] > 2.5).sum())

# Exit load validation
print((df["exit_load_pct"] < 0).sum())

# SIP validation
print((df["min_sip_amount"] <= 0).sum())

# Lumpsum validation
print((df["min_lumpsum_amount"] <= 0).sum())

#dataset already pura clean heee yeh sirf checking kii baki phle teen 2,8,7 vale datasets ko observe krkeee
# Save
df.to_csv(output_file, index=False)

print("Fund Master Validation Completed.")
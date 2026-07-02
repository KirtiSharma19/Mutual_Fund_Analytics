import pandas as pd
import os

input_file = "data/raw/08_investor_transactions.csv"
output_file = "data/processed/08_investor_transactions_cleaned.csv"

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

#fix date formats
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Transaction Type Cleaning
print(df["transaction_type"].unique()) 

df["transaction_type"] = df["transaction_type"].str.strip().str.lower()
df["transaction_type"] = df["transaction_type"].replace({
    "sip" : "SIP",
    "monthly_sip" : "SIP",
    "redemption" : "Redemption",
    "lumpsum" : "Lumpsum"
})
print("=" * 80)

#validate amount > 0
print((df["amount_inr"] <= 0).sum())

df["amount_inr"] = df["amount_inr"] > 0
print("After validation : \namount > 0 is : ")
print((df["amount_inr"] > 0).sum())
print("=" * 80)

#check KYC status enum values
print(df["kyc_status"].unique())

df["kyc_status"] =df["kyc_status"].str.strip().str.title()
valid_status = ["Verified" , "Pending"]
'''checking the status'''
df["kyc_status"] = df["kyc_status"].isin(valid_status)
print(df["kyc_status"].sum())
print("Verification successful!")
print("=" * 80)

print(df.shape)
print(df["transaction_type"].unique())
print(df["kyc_status"].unique())

df.to_csv(output_file, index=False)
print("Cleaning successfully done!")
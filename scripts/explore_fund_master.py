import pandas as pd

df = pd.read_csv("data/raw/01_fund_master.csv")
print(df.head())
print(df.columns)

columns_name = ["fund_house","category","sub_category","risk_category"]

for column in columns_name:
    print("=" * 60)
    print(f"{column}")
    print(df[f"{column}"].unique())#yeh nunique yeh btaata he ki kya unique values hongi
    print(df[f"{column}"].nunique())#yeh nunique yeh btaata he ki kitni no. of unique values hongi
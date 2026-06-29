import pandas as pd

fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

print(fund_master.columns)
print(nav_history.columns)

validation = fund_master["amfi_code"].isin(nav_history["amfi_code"])
print(validation)
print(validation.value_counts())
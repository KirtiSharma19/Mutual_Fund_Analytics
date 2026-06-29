import pandas as pd
import os

folder_path = "data/raw"
files = os.listdir(folder_path)
for file in files:
    if file.endswith(".csv"):
        file_path = os.path.join(folder_path,file)
        df = pd.read_csv(file_path)
        print("="*10)
        print(f"\nDataset : {file}")

        print("\nShape:")
        print(df.shape)

        print("\nData type: ")
        print(df.dtypes)

        print("\nfirst 5 rows:")
        print(df.head())

        print("\nMissing values :")
        print(df.isnull().sum())

        print("\nDuplicate values :")
        print(df.duplicated().sum())
        
        print("="*10)
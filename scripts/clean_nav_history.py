import pandas as pd
import os

# Current project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_file = os.path.join(BASE_DIR, "data", "raw", "02_nav_history.csv")
output_file = os.path.join(BASE_DIR, "data", "processed", "02_nav_cleaned_history.csv")

# Make sure processed folder exists
os.makedirs(os.path.dirname(output_file), exist_ok=True)

df = pd.read_csv(input_file)

# Parse date
df["date"] = pd.to_datetime(df["date"])

# Sort
df = df.sort_values(by=["amfi_code", "date"])

# Fill missing NAV
df["nav"] = df["nav"].ffill()

# Remove duplicates
df = df.drop_duplicates()

# Save
df.to_csv(output_file, index=False)

print("NAV history cleaned successfully!")
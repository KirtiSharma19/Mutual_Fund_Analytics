import requests
import pandas as pd

'''url = "https://api.mfapi.in/mf/125497"
response = requests.get(url)

data = response.json()
print(data.keys())
print(data["meta"])
print(data["data"][0:3])
df = pd.DataFrame(data["data"])
print(df.head())
df.to_csv("data/raw/live_nav.csv",index=False)
print("csv file created successfully!")'''

schema_codes = [
    119551,
    120503,
    118632,
    119092,
    120841
]
for code in schema_codes:
    print("="*60)
    print(f"fetching code : {code}")

    url = f"https://api.mfapi.in/mf/{code}"
    response = requests.get(url)

    data = response.json()

    if data["status"] != "SUCCESS":
        print("Api failed!")
        continue

    df = pd.DataFrame(data["data"])
    filename = f"data/raw/{code}.csv"
    df.to_csv(filename,index=False)

    print(f"filename: {filename} created successfully!")
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy import text

engine = create_engine("sqlite:///bluestock_mf.db")

with open("sql/schema.sql", "r") as file:
    schema = file.read()

with engine.connect() as conn:
    raw_conn = conn.connection
    raw_conn.executescript(schema)
    conn.commit()

print("Tables Created Successfully\n")

fund = pd.read_csv("data/processed/01_fund_master_cleaned.csv")
nav = pd.read_csv("data/processed/02_nav_cleaned_history.csv")
performance = pd.read_csv("data/processed/07_cleaned_scheme_performance.csv")
transaction = pd.read_csv("data/processed/08_investor_transactions_cleaned.csv")
print("CSV Files Loaded Successfully\n")

print("Loading dim_fund...")
fund.to_sql(
    "dim_fund",
    engine,
    if_exists="append",
    index=False
)
print("dim_fund Loaded\n")

print("Loading fact_nav...")
nav.to_sql(
    "fact_nav",
    engine,
    if_exists="append",
    index=False
)
print("fact_nav Loaded\n")

print("Loading fact_performance...")
performance.to_sql(
    "fact_performance",
    engine,
    if_exists="append",
    index=False
)
print("fact_performance Loaded\n")

print("Loading fact_transaction...")
transaction.to_sql(
    "fact_transaction",
    engine,
    if_exists="append",
    index=False
)
print("fact_transaction Loaded\n")

print("=" * 50)
print("DATABASE VERIFICATION")
print("=" * 50)
tables = [
    "dim_fund",
    "fact_nav",
    "fact_performance",
    "fact_transaction"
]

with engine.connect() as conn:
    for table in tables:
        result = conn.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        )
        db_count = result.fetchone()[0]
        print(f"{table:<20} : {db_count}")

print("=" * 50)

print("\nCSV ROW COUNTS")

print(f"dim_fund           : {len(fund)}")
print(f"fact_nav           : {len(nav)}")
print(f"fact_performance   : {len(performance)}")
print(f"fact_transaction   : {len(transaction)}")

print("Database Loaded Successfully.")
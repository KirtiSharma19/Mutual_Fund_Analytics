from sqlalchemy import create_engine
from sqlalchemy import text

# Database Connection
engine = create_engine("sqlite:///bluestock_mf.db")

# Read SQL Queries
with open("sql/queries.sql", "r") as file:
    queries = file.read()

# Split Queries
query_list = queries.split(";")

# Execute Queries
with engine.connect() as conn:

    for query in query_list:

        query = query.strip()

        if query:
            print(query)
            result = conn.execute(text(query))

            if result.returns_rows:

                rows = result.fetchall()

                for row in rows:
                    print(row)

            print("=" * 60)
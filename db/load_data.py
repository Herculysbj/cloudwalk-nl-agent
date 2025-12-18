import pandas as pd
from sqlalchemy import create_engine

CSV_PATH = "data/Operations_analyst_data.csv"
DB_PATH = "db/database.db"

engine = create_engine(f"sqlite:///{DB_PATH}")

df = pd.read_csv(CSV_PATH, parse_dates=["day"])

df.to_sql("transactions", engine, if_exists="replace", index=False)

print("Database created successfully.")
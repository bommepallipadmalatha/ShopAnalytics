
import sys
from pathlib import Path

# Add project root to Python path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from backend.database import engine

file_path = "data/processed/enriched_sales.csv"
df = pd.read_csv(file_path)

df.to_sql(
    name="sales_analysis",
    con=engine,
    if_exists="append",
    index=False
)

print("Sales data successfully inserted into MySQL!")
print("Total records inserted:", len(df))

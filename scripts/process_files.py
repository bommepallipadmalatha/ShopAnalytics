
from pathlib import Path
import pandas as pd

RAW_FOLDER = Path("data/raw")
OUTPUT_FOLDER = Path("data/processed")

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

all_data = []

for file in RAW_FOLDER.iterdir():

    if file.suffix.lower() == ".csv":
        df = pd.read_csv(file)

    elif file.suffix.lower() in [".xlsx", ".xls"]:
        df = pd.read_excel(file)

    else:
        continue

    df["source_file"] = file.name

    all_data.append(df)

    print(f"Processed: {file.name} | Rows: {len(df)}")

if all_data:

    combined = pd.concat(all_data, ignore_index=True)

    combined.drop_duplicates(inplace=True)

    combined = combined.dropna(how="all")

    output_file = OUTPUT_FOLDER / "combined_data.csv"

    combined.to_csv(output_file, index=False)

    print("\nProcessing completed!")
    print("Total rows:", len(combined))
    print("Total columns:", len(combined.columns))
    print("Saved:", output_file)

else:
    print("No CSV or Excel files found in data/raw.")

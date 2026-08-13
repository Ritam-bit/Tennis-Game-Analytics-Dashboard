import json
import pandas as pd
from pathlib import Path

# FOLDERS
JSON_FOLDER = Path("json_data")
CSV_FOLDER = Path("csv_data")

CSV_FOLDER.mkdir(exist_ok=True)

# PROCESS ALL JSON FILES
for json_file in JSON_FOLDER.glob("*.json"):

    try:
        print(f"\nProcessing: {json_file.name}")

        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        df = None

        # CASE 1 : JSON is a LIST
    
        if isinstance(data, list):

            df = pd.json_normalize(
                data,
                sep="_"
            )

        # CASE 2 : JSON is a DICTIONARY
        
        elif isinstance(data, dict):

            found_list = False

            for key, value in data.items():

                if isinstance(value, list):

                    print(f"Found list key -> {key}")

                    df = pd.json_normalize(
                        value,
                        sep="_"
                    )

                    found_list = True
                    break

            # No list found
            if not found_list:

                df = pd.json_normalize(
                    data,
                    sep="_"
                )

    # SAVE CSV

        if df is not None and not df.empty:

            csv_name = json_file.stem + ".csv"

            csv_path = CSV_FOLDER / csv_name

            df.to_csv(
                csv_path,
                index=False,
                encoding="utf-8-sig"
            )

            print(f"Saved: {csv_name}")
            print(f"Rows: {len(df)}")
            print(f"Columns: {len(df.columns)}")

        else:
            print("No usable data found.")

    except Exception as e:

        print(f"Error in {json_file.name}")
        print(e)

print("\nAll JSON files converted successfully.")
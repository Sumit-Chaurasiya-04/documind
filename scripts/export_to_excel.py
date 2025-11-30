import pickle
import pandas as pd
import os

DB_PATH = "metadata.pkl"
EXPORT_PATH = "documind_export.xlsx"

def export():
    if not os.path.exists(DB_PATH):
        print("No database found. Run the app and ingest data first.")
        return

    print("Loading database...")
    with open(DB_PATH, 'rb') as f:
        data = pickle.load(f)

    if not data:
        print("Database is empty.")
        return

    df = pd.DataFrame(data)
    
    print(f"Exporting {len(df)} records to {EXPORT_PATH}...")
    df.to_excel(EXPORT_PATH, index=False)
    print("Export complete.")

if __name__ == "__main__":
    export()
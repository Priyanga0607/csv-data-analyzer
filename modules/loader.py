import pandas as pd

def load_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        print("✅ CSV file loaded successfully")
        return df
    except FileNotFoundError:
        print("❌ File not found")
        return None

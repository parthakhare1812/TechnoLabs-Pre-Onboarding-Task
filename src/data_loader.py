import os
import pandas as pd

def load_data():
    try:
        # Get project root directory
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(BASE_DIR, "data", "data.csv")

        print(f"📂 Loading data from: {file_path}")

        df = pd.read_csv(file_path)

        print("✅ Data loaded successfully!\n")
        return df

    except FileNotFoundError:
        print("❌ Error: data.csv not found. Please generate the dataset first.")
        return None

    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return None
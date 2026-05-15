import os
import pandas as pd
import numpy as np

def generate_data():
    print("🚀 Generating synthetic data...")

    np.random.seed(42)

    data = {
        "age": np.random.randint(18, 60, 100),
        "salary": np.random.randint(20000, 100000, 100),
        "experience": np.random.randint(1, 20, 100)
    }

    df = pd.DataFrame(data)

    # ✅ Absolute path (fixes all path issues)
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(BASE_DIR, "data")

    # ✅ Ensure folder exists
    os.makedirs(data_dir, exist_ok=True)

    file_path = os.path.join(data_dir, "data.csv")

    df.to_csv(file_path, index=False)

    print(f"✅ File successfully saved at:\n{file_path}")

if __name__ == "__main__":
    generate_data()
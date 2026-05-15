import pandas as pd

def clean_data(df):
    if df is None:
        print("❌ No data to clean.")
        return None

    print("🧹 Starting data cleaning...\n")

    # Remove duplicates
    initial_shape = df.shape
    df = df.drop_duplicates()
    print(f"✔ Removed duplicates: {initial_shape[0] - df.shape[0]} rows")

    # Handle missing values
    missing_before = df.isnull().sum().sum()
    df = df.fillna(method="ffill")
    missing_after = df.isnull().sum().sum()

    print(f"✔ Missing values before: {missing_before}")
    print(f"✔ Missing values after: {missing_after}")

    # Ensure correct data types (optional but good practice)
    df["age"] = df["age"].astype(int)
    df["salary"] = df["salary"].astype(int)
    df["experience"] = df["experience"].astype(int)

    print("\n✅ Data cleaning completed!\n")

    return df
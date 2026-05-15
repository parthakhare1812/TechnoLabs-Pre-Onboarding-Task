def basic_analysis(df):
    if df is None:
        print("❌ No data available for analysis.")
        return

    print("📊 Starting Data Analysis...\n")

    print("🔹 Dataset Info:")
    print(df.info())

    print("\n🔹 Statistical Summary:")
    print(df.describe())

    print("\n🔹 Correlation Matrix:")
    print(df.corr())

    print("\n🔹 Column-wise Mean Values:")
    print(df.mean())

    print("\n🔹 Column-wise Median Values:")
    print(df.median())

    print("\n✅ Analysis completed!\n")
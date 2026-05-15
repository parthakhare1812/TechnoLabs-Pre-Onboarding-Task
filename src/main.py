from data_loader import load_data
from data_cleaning import clean_data
from analysis import basic_analysis
from visualization import plot_data

def main():
    print("🚀 Starting EDA Pipeline...\n")

    # Step 1: Load data
    df = load_data()

    # Step 2: Clean data
    df = clean_data(df)

    # Step 3: Analyze data
    basic_analysis(df)

    # Step 4: Visualize data
    plot_data(df)

    print("🎯 EDA Pipeline Completed Successfully!")

if __name__ == "__main__":
    main()
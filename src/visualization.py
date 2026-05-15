import os
import matplotlib.pyplot as plt
import seaborn as sns

def plot_data(df):
    if df is None:
        print("❌ No data available for visualization.")
        return

    print("📈 Generating visualizations...\n")

    # Set style
    sns.set(style="whitegrid")

    # Get project root
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(BASE_DIR, "outputs", "figures")

    os.makedirs(output_dir, exist_ok=True)

    # 📊 Salary Distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(df["salary"], kde=True)
    plt.title("Salary Distribution")
    plt.savefig(os.path.join(output_dir, "salary_distribution.png"))
    plt.close()

    # 📊 Age Distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(df["age"], kde=True)
    plt.title("Age Distribution")
    plt.savefig(os.path.join(output_dir, "age_distribution.png"))
    plt.close()

    # 📊 Correlation Heatmap
    plt.figure(figsize=(8, 5))
    sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.savefig(os.path.join(output_dir, "correlation_heatmap.png"))
    plt.close()

    print(f"✅ Visualizations saved in: {output_dir}\n")
import pandas as pd
import numpy as np

# -----------------------------
# Load Data
# -----------------------------
def load_data(filepath):
    df = pd.read_csv(filepath)
    print("Data Loaded:", df.shape)
    return df


# -----------------------------
# Analysis
# -----------------------------
def analyze_data(df):
    print("\n--- TASK 3: DATA ANALYSIS ---")

    # -----------------------------
    # 1. Avg score per category
    # -----------------------------
    avg_score = df.groupby("category")["score"].mean()
    print("\nAverage Score per Category:\n", avg_score)

    # -----------------------------
    # 2. Engagement per category
    # -----------------------------
    engagement = df.groupby("category")["engagement"].mean()
    print("\nAverage Engagement per Category:\n", engagement)

    # -----------------------------
    # 3. NumPy Statistics
    # -----------------------------
    scores = df["score"].values

    print("\nScore Statistics:")
    print("Mean:", np.mean(scores))
    print("Median:", np.median(scores))
    print("Std Dev:", np.std(scores))
    print("Variance:", np.var(scores))

    # -----------------------------
    # 4. Top 5 Stories (by engagement)
    # -----------------------------
    top_stories = df.sort_values(by="engagement", ascending=False).head(5)
    print("\nTop 5 Stories:\n", top_stories[["title", "category", "engagement"]])

    # -----------------------------
    # 5. Most popular category
    # -----------------------------
    popular_category = df.groupby("category")["engagement"].sum().idxmax()
    print("\nMost Popular Category:", popular_category)

    return avg_score, engagement, top_stories


# -----------------------------
# Run
# -----------------------------
if __name__ == "__main__":
    df = load_data("data/processed_trends.csv")
    analyze_data(df)
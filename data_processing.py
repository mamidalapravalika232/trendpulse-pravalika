import json
import pandas as pd
import os

# -----------------------------
# Load JSON
# -----------------------------pyht
def load_json(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        print(f"Loaded {len(data)} records from JSON")
        return data
    except Exception as e:
        print(f"Error loading JSON: {e}")
        return []


# -----------------------------
# Data Processing
# -----------------------------
def process_data(data):
    df = pd.DataFrame(data)

    print("\nInitial Shape:", df.shape)

    # -----------------------------
    # 1. Remove duplicates
    # -----------------------------
    df = df.drop_duplicates(subset=["post_id"])

    # -----------------------------
    # 2. Handle missing values
    # -----------------------------
    df["author"] = df["author"].fillna("unknown")
    df["score"] = df["score"].fillna(0)
    df["num_comments"] = df["num_comments"].fillna(0)

    # -----------------------------
    # 3. Remove invalid rows
    # -----------------------------
    df = df[df["title"].notna()]

    # -----------------------------
    # 4. Data type conversion
    # -----------------------------
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].astype(int)

    # -----------------------------
    # 5. Text cleaning
    # -----------------------------
    df["title"] = df["title"].str.strip()
    df["category"] = df["category"].str.lower()

    # -----------------------------
    # 6. Feature Engineering (IMPORTANT 🔥)
    # -----------------------------

    # Title length (useful for analysis)
    df["title_length"] = df["title"].apply(len)

    # Engagement score (custom metric)
    df["engagement"] = df["score"] + df["num_comments"]

    # -----------------------------
    # 7. Sort data (optional but useful)
    # -----------------------------
    df = df.sort_values(by="engagement", ascending=False)

    print("Cleaned Shape:", df.shape)

    return df


# -----------------------------
# Save CSV
# -----------------------------
def save_csv(df):
    if not os.path.exists("data"):
        os.makedirs("data")

    filepath = "data/processed_trends.csv"
    df.to_csv(filepath, index=False)

    print(f"\nProcessed data saved to {filepath}")
    print(f"Total records: {len(df)}")


# -----------------------------
# Run Script
# -----------------------------
if __name__ == "__main__":
    file_path = "data/trends_20260414.json"  # update if needed

    raw_data = load_json(file_path)
    df = process_data(raw_data)
    save_csv(df)
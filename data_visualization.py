import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/processed_trends.csv")

# -----------------------------
# 1. Avg Score per Category
# -----------------------------
avg_score = df.groupby("category")["score"].mean()

plt.figure()
avg_score.plot(kind="bar")
plt.title("Average Score per Category")
plt.xlabel("Category")
plt.ylabel("Average Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------
# 2. Engagement per Category
# -----------------------------
engagement = df.groupby("category")["engagement"].mean()

plt.figure()
engagement.plot(kind="bar")
plt.title("Average Engagement per Category")
plt.xlabel("Category")
plt.ylabel("Engagement")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------
# 3. Category Distribution
# -----------------------------
category_counts = df["category"].value_counts()

plt.figure()
category_counts.plot(kind="pie", autopct="%1.1f%%")
plt.title("Category Distribution")
plt.ylabel("")
plt.tight_layout()
plt.show()

# -----------------------------
# 4. Top 5 Authors
# -----------------------------
top_authors = df["author"].value_counts().head(5)

plt.figure()
top_authors.plot(kind="bar")
plt.title("Top 5 Authors")
plt.xlabel("Author")
plt.ylabel("Posts Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------
# 5. Score Distribution (NEW 🔥)
# -----------------------------
plt.figure()
df["score"].plot(kind="hist", bins=20)
plt.title("Score Distribution")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()
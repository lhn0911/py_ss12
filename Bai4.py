import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

np.random.seed(42)
n_points = 100

scores_A = np.random.normal(loc=70, scale=5, size=n_points)
scores_B = np.random.normal(loc=75, scale=8, size=n_points)
scores_C = np.random.normal(loc=65, scale=6, size=n_points)

df = pd.DataFrame({
    "score": np.concatenate([scores_A, scores_B, scores_C]),
    "group": ["A"]*n_points + ["B"]*n_points + ["C"]*n_points
})

group_stats = df.groupby("group")["score"].agg(["mean", "std"]).reset_index()
print(group_stats)

plt.figure(figsize=(8, 6))
sns.barplot(
    data=df,
    x="group",
    y="score",
    hue="group",
    errorbar='sd',
    palette=["#FFA07A", "#87CEFA", "#90EE90"],
    capsize=0.1,
    dodge=False
)

plt.title("Điểm trung bình theo từng nhóm", fontsize=16)
plt.xlabel("Nhóm", fontsize=12)
plt.ylabel("Điểm trung bình", fontsize=12)
plt.ylim(0, 100)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

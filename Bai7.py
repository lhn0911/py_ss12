import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

np.random.seed(42)

n_A = 120
n_B = 130
n_C = 110

scores_A = np.random.normal(loc=70, scale=5, size=n_A)
scores_B = np.random.normal(loc=75, scale=8, size=n_B)
scores_C = np.random.normal(loc=65, scale=6, size=n_C)

df = pd.DataFrame({
    "score": np.concatenate([scores_A, scores_B, scores_C]),
    "major": ["A"]*n_A + ["B"]*n_B + ["C"]*n_C
})

fig, axes = plt.subplots(1, 3, figsize=(18, 6))
plt.subplots_adjust(wspace=0.3)

sns.boxplot(data=df, x='major', y='score', hue='major',
            palette='pastel', dodge=False, ax=axes[0], legend=False)
axes[0].set_title("Boxplot điểm theo nhóm", fontsize=14)
axes[0].set_xlabel("Nhóm ngành")
axes[0].set_ylabel("Điểm")

sns.violinplot(data=df, x='major', y='score', hue='major',
               palette='Set2', dodge=False, ax=axes[1], legend=False)
axes[1].set_title("Violinplot điểm theo nhóm", fontsize=14)
axes[1].set_xlabel("Nhóm ngành")
axes[1].set_ylabel("Điểm")

sns.barplot(data=df, x='major', y='score', hue='major',
            palette='Set3', dodge=False, ax=axes[2], legend=False)
axes[2].set_title("Mean điểm theo nhóm (+/- SD)", fontsize=14)
axes[2].set_xlabel("Nhóm ngành")
axes[2].set_ylabel("Điểm trung bình")

plt.show()

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

np.random.seed(42)
n_students = 150

hours = np.random.randint(1, 11, size=n_students)
major = np.random.choice(['A', 'B', 'C'], size=n_students)
score = hours * 10 + np.random.normal(0, 5, size=n_students) + np.where(
    major == 'A', 0, np.where(major == 'B', 5, -5))

df = pd.DataFrame({
    "hours": hours,
    "score": score,
    "major": major
})

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
plt.subplots_adjust(hspace=0.3, wspace=0.3)

sns.histplot(df['score'], bins=15, color='skyblue', kde=True, ax=axes[0, 0])
axes[0, 0].set_title("Phân phối điểm thi", fontsize=14)
axes[0, 0].set_xlabel("Điểm")
axes[0, 0].set_ylabel("Tần suất / Mật độ")

sns.scatterplot(data=df, x='hours', y='score', hue='major',
                palette='Set2', s=80, alpha=0.8, ax=axes[0, 1])
axes[0, 1].set_title("Giờ học vs Điểm thi", fontsize=14)
axes[0, 1].set_xlabel("Số giờ học")
axes[0, 1].set_ylabel("Điểm thi")

sns.boxplot(data=df, x='major', y='score', hue='major',
            palette='pastel', dodge=False, ax=axes[1, 0], legend=False)
axes[1, 0].set_title("Phân phối điểm theo nhóm ngành", fontsize=14)
axes[1, 0].set_xlabel("Nhóm ngành")
axes[1, 0].set_ylabel("Điểm thi")

df_sorted = df.sort_values('score').reset_index(drop=True)
df_sorted['rank'] = df_sorted.index + 1
sns.lineplot(data=df_sorted, x='rank', y='score', marker='o',
             color='coral', linewidth=2, ax=axes[1, 1])
axes[1, 1].set_title("Điểm theo thứ tự xếp hạng", fontsize=14)
axes[1, 1].set_xlabel("Thứ tự xếp hạng")
axes[1, 1].set_ylabel("Điểm thi")

plt.show()

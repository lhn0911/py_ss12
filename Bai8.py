import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
days = np.arange(1, 61)

revenue = 50 + 2 * days + np.random.normal(0, 8, size=len(days))

revenue[15] += 40
revenue[45] += 50

df = pd.DataFrame({"day": days, "revenue": revenue})

plt.figure(figsize=(12, 6))
sns.lineplot(data=df, x='day', y='revenue', marker='o',
             linewidth=2, label='Doanh thu thực tế', color='skyblue')

sns.regplot(data=df, x='day', y='revenue', scatter=False, label='Xu hướng tuyến tính',
            color='orange', line_kws={'linewidth': 2, 'linestyle': '--'})

spike_idx = [15, 45]

for idx in spike_idx:
    plt.annotate(
        "Doanh thu đột biến",
        xy=(df.loc[idx, 'day'], df.loc[idx, 'revenue']),
        xytext=(df.loc[idx, 'day']+1, df.loc[idx, 'revenue']+10),
        arrowprops=dict(facecolor='red', arrowstyle="->", lw=2),
        fontsize=12,
        color='red'
    )

plt.title("Doanh thu 60 ngày với xu hướng tuyến tính và điểm bất thường", fontsize=16)
plt.xlabel("Ngày", fontsize=12)
plt.ylabel("Doanh thu", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()

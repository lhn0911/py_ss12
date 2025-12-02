import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
n_students = 60

hours = np.random.randint(1, 11, size=n_students)
score = hours * 10 + np.random.normal(0, 5, size=n_students)

df = pd.DataFrame({
    "hours": hours,
    "score": score
})

max_idx = df['score'].idxmax()
min_idx = df['score'].idxmin()

max_point = df.loc[max_idx]
min_point = df.loc[min_idx]

plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='hours', y='score',
                s=80, color='skyblue', alpha=0.8)

plt.annotate(
    "Max Score",
    xy=(max_point['hours'], max_point['score']),
    xytext=(max_point['hours']+0.2, max_point['score']+0.2),
    arrowprops=dict(facecolor='green', arrowstyle="->", lw=2),
    fontsize=12,
    color='green'
)

plt.annotate(
    "Min Score",
    xy=(min_point['hours'], min_point['score']),
    xytext=(min_point['hours']+0.2, min_point['score']-3),
    arrowprops=dict(facecolor='red', arrowstyle="->", lw=2),
    fontsize=12,
    color='red'
)

plt.title("Mối quan hệ giữa giờ học và điểm thi", fontsize=16)
plt.xlabel("Số giờ học", fontsize=12)
plt.ylabel("Điểm thi", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

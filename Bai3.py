import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

np.random.seed(42)
n_students = 200

scores = np.random.normal(loc=6, scale=2, size=n_students)

scores = np.clip(scores, 0, 10)

plt.figure(figsize=(10, 6))

sns.histplot(
    scores,
    bins=15,
    color='skyblue',
    alpha=0.6,
    stat='density',
    edgecolor='black'
)

sns.kdeplot(
    scores,
    color='red',
    linewidth=2
)

plt.title("Phân phối điểm thi của 200 học sinh", fontsize=16)
plt.xlabel("Điểm thi", fontsize=12)
plt.ylabel("Tần suất / Mật độ", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

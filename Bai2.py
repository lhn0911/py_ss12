import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

np.random.seed(42)
n_samples = 50

hours = np.random.randint(1, 11, size=n_samples)
difficulty = np.random.choice([1, 2, 3], size=n_samples)

score = hours * 10 - difficulty * 5 + np.random.normal(0, 5, size=n_samples)

df = pd.DataFrame({
    "hours": hours,
    "score": score,
    "difficulty": difficulty
})

plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=df,
    x="hours",
    y="score",
    hue="difficulty",
    palette="Set2",
    s=100,
    alpha=0.8
)

plt.title("Mối quan hệ giữa giờ học và điểm theo mức độ khó", fontsize=16)
plt.xlabel("Số giờ học", fontsize=12)
plt.ylabel("Điểm số", fontsize=12)
plt.legend(title="Mức độ khó", fontsize=10, title_fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

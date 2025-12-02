import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
n_students = 600

hours = np.random.randint(1, 11, size=n_students)

score = hours * 10 + np.random.normal(0, 7, size=n_students)
major = np.random.choice(['A', 'B', 'C'], size=n_students)

df = pd.DataFrame({
    'hours': hours,
    'score': score,
    'major': major
})

fig, axes = plt.subplots(1, 3, figsize=(20, 6))
plt.subplots_adjust(wspace=0.3)

sns.histplot(df['score'], bins=20, kde=True, color='skyblue', ax=axes[0])
axes[0].set_title("Phân phối điểm thi", fontsize=14)
axes[0].set_xlabel("Điểm")
axes[0].set_ylabel("Tần suất / Mật độ")

sns.scatterplot(data=df, x='hours', y='score', hue='major',
                palette='Set2', s=60, alpha=0.7, ax=axes[1])
axes[1].set_title("Giờ học vs Điểm thi", fontsize=14)
axes[1].set_xlabel("Số giờ học")
axes[1].set_ylabel("Điểm thi")
axes[1].legend(title="Major")

sns.boxplot(data=df, x='major', y='score',
            hue='major', palette='pastel', ax=axes[2])
axes[2].set_title("Phân phối điểm theo Major", fontsize=14)
axes[2].set_xlabel("Nhóm ngành")
axes[2].set_ylabel("Điểm thi")

plt.tight_layout()
plt.savefig("dashboard_session2.png", dpi=300)
plt.show()

print("Nhận xét:")
print("1. Phân phối điểm: tập trung quanh 50–100, dạng gần chuẩn, có một vài điểm lệch do noise.")
print("2. Hours–score: điểm tăng theo số giờ học, mối quan hệ tuyến tính tích cực, nhưng có dao động.")
print("3. Major: median các nhóm gần nhau, nhưng độ phân tán khác nhau; Major B có thể rộng hơn do random noise.")

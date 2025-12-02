import matplotlib.pyplot as plt
import numpy as np

days = np.arange(1, 15)
np.random.seed(42)

base_revenue = 1000
noise = np.random.randint(-200, 200, size=14)
revenue = base_revenue + noise

plt.figure(figsize=(10, 6))
plt.plot(days, revenue, marker='o', color='skyblue', linewidth=2, markersize=8)

plt.title("Doanh thu 14 ngày gần nhất", fontsize=16)
plt.xlabel("Ngày", fontsize=12)
plt.ylabel("Doanh thu", fontsize=12)

plt.xticks(ticks=range(2, 15, 2))

plt.tight_layout()
plt.show()

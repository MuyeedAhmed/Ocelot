import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

# # AP ND
# points = [[26843543.5, -0.66128], [-26843548.08666, -1], [-2, -46494386]]

# plt.figure(figsize=(6, 6))

# plt.scatter(26843543.5, -0.66128, color='blue', s=50)
# plt.scatter(-26843548.08666, -1, color='red', s=50)
# plt.scatter(-2, -46494386, color='green', s=50)

# plt.text(26843543.5, -1000000.66128, "Cluster 1", fontsize=12, ha='right',va='top')
# plt.text(-26843548.08666, -1000000, "Cluster 2", fontsize=12, ha='left', va='top')
# plt.text(0, -45494386, "Cluster 3", fontsize=12, ha='center', va='bottom')

# plt.xlabel('X-axis', fontsize=12)
# plt.ylabel('Y-axis', fontsize=12)
# plt.grid(False)

# plt.show()

plt.figure(figsize=(6, 6))

plt.scatter(26843543.5, -0.66128, color='blue', s=50)
plt.scatter(-26843548.08666, -1, color='blue', s=50)
plt.scatter(-2, -46494386, color='green', s=50)

# plt.text(26843543.5, -1000000.66128, "Cluster 1", fontsize=12, ha='right',va='top')
# plt.text(-26843548.08666, -1000000, "Cluster 2", fontsize=12, ha='left', va='top')
plt.text(0, -1000000, "Cluster 1", fontsize=12, ha='center', va='bottom')
plt.text(0, -45494386, "Cluster 2", fontsize=12, ha='center', va='bottom')
ellipse = Ellipse((-2.29333, -0.83064), 64424509, 5000000, edgecolor='blue', facecolor='none', linewidth=1)
plt.gca().add_patch(ellipse)

plt.xlabel('X-axis', fontsize=12)
plt.ylabel('Y-axis', fontsize=12)
plt.grid(False)

plt.show()


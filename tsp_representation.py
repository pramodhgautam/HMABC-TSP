import matplotlib.pyplot as plt
import numpy as np

# Example city coordinates (random for illustration)
cities = np.array([
    [1, 3], [4, 7], [8, 2], [6, 6], [3, 8], [7, 1]
])

# Example permutation encoding (order of visiting cities)
permutation = [0, 4, 1, 3, 5, 2]

# Create figure and axes
fig, axs = plt.subplots(1, 2, figsize=(10, 4))

# (a) Permutation encoding as a sequence
axs[0].axis('off')
axs[0].set_title('(a) Permutation Encoding')
encoding_str = ' → '.join(str(i+1) for i in permutation)
axs[0].text(0.5, 0.5, encoding_str, fontsize=14, ha='center', va='center')

# (b) Corresponding tour plot
axs[1].set_title('(b) Corresponding Tour')
tour_coords = cities[permutation + [permutation[0]]]  # close the tour
axs[1].plot(tour_coords[:, 0], tour_coords[:, 1], '-o', color='blue')
for i, (x, y) in enumerate(cities):
    axs[1].text(x, y, str(i+1), fontsize=12, ha='right', va='bottom')
axs[1].set_xlim(0, 10)
axs[1].set_ylim(0, 10)
axs[1].set_aspect('equal')
axs[1].grid(True)

plt.tight_layout()
plt.savefig('tsp_representation.png', dpi=300)
# plt.show()  # Uncomment to display

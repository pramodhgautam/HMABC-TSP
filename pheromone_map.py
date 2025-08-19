import numpy as np
import matplotlib.pyplot as plt

# Simulate pheromone concentrations over a 10x10 grid
grid_size = 10
iterations = 20

# Create an array to hold pheromone concentration at each grid cell over iterations
pheromone = np.zeros((iterations, grid_size, grid_size))

# Simulate pheromone updates (increasing and diffusing over iterations)
for t in range(iterations):
    base = np.exp(-((np.arange(grid_size) - t/2)**2)[:, None] / 10) * np.exp(-((np.arange(grid_size) - t/3)**2)[None, :] / 10)
    pheromone[t] = base + np.random.rand(grid_size, grid_size) * 0.1

# Plot pheromone concentration for the last iteration as heatmap
plt.figure(figsize=(6,5))
plt.imshow(pheromone[-1], cmap='viridis', interpolation='nearest')
plt.colorbar(label='Pheromone concentration')
plt.title('Pheromone Concentration Map (Iteration {})'.format(iterations))
plt.xlabel('X coordinate')
plt.ylabel('Y coordinate')
plt.tight_layout()

# Save image
plt.savefig('pheromone_map.png', dpi=300)

# Optional to display the plot if you want
# plt.show()

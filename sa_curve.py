import numpy as np
import matplotlib.pyplot as plt

# Simulated annealing example data
iterations = np.arange(1, 101)
# Simulated cost decreasing over iterations with some noise
cost = 100 * np.exp(-0.05 * iterations) + 5 * np.random.randn(100)

plt.figure(figsize=(8,4))
plt.plot(iterations, cost, label='Simulated Annealing')
plt.xlabel('Iteration')
plt.ylabel('Cost / Objective Value')
plt.title('Typical Simulated Annealing Convergence Curve')
plt.grid(True)
plt.legend()
plt.tight_layout()

# Save figure as PNG
plt.savefig('sa_curve.png', dpi=300)

# Optional: show the plot (comment this out if running headless)
# plt.show()

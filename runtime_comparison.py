import matplotlib.pyplot as plt
import numpy as np

# Problem instances (e.g., number of cities in each TSP problem)
problem_names = ['burma14', 'ulysses16', 'eil51', 'berlin52', 'eil76', 'rat99']
problem_sizes = [14, 16, 51, 52, 76, 99]

# Runtimes in milliseconds (example values from your LaTeX table)
# AS: Artificial Bee Colony variant (baseline)
as_runtime = np.array([124, 217, 1842, 2105, 4876, 8921])
# HMABC: Your algorithm
hmabc_runtime = np.array([89, 142, 1257, 1436, 3258, 6104])

# Plotting
plt.figure(figsize=(7, 4))
plt.plot(problem_sizes, as_runtime, marker='o', label='AS (Baseline)', color='tab:blue')
plt.plot(problem_sizes, hmabc_runtime, marker='s', label='HMABC', color='tab:orange')

plt.yscale('log')
plt.xticks(problem_sizes, problem_names, rotation=45)
plt.xlabel('TSP Problem Instance')
plt.ylabel('Runtime (ms, log scale)')
plt.title('Runtime Scaling Across Problem Sizes')
plt.grid(True, which="both", linestyle='--', linewidth=0.5)
plt.legend()
plt.tight_layout()

# Save for LaTeX
plt.savefig('runtime_comparison.png', dpi=300)
plt.show()

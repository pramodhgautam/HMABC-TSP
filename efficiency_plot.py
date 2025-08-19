import matplotlib.pyplot as plt
import numpy as np

# Example TSP problem instances
problem_names = ['burma14', 'ulysses16', 'eil51', 'berlin52', 'eil76', 'rat99']
problem_sizes = [14, 16, 51, 52, 76, 99]

# Function evaluations (sample data)
as_eval = [1500, 2400, 9200, 9500, 16500, 22100]
hmabc_eval = [1000, 1800, 7400, 7650, 12100, 17400]

# Plotting
plt.figure(figsize=(7, 4))
plt.plot(problem_sizes, as_eval, marker='o', label='AS (Baseline)', color='tab:green')
plt.plot(problem_sizes, hmabc_eval, marker='s', label='HMABC', color='tab:red')

plt.xlabel('Problem Size (No. of Cities)')
plt.ylabel('Function Evaluations')
plt.title('Function Evaluations vs. Problem Size')
plt.xticks(problem_sizes, problem_names, rotation=45)
plt.grid(True, linestyle='--', linewidth=0.5)
plt.legend()
plt.tight_layout()

# Save image for LaTeX
plt.savefig('efficiency_plot.png', dpi=300)
plt.show()

import matplotlib.pyplot as plt

# Sample data
iterations = list(range(1, 51))
hmabc = [1000 / (i**0.5 + 1) + 300 for i in iterations]
ga = [1000 / (i**0.45 + 1.2) + 350 for i in iterations]
aco = [1000 / (i**0.4 + 1.5) + 370 for i in iterations]

# Plot
plt.figure(figsize=(8, 4))
plt.plot(iterations, hmabc, label='HMABC', linewidth=2)
plt.plot(iterations, ga, label='Genetic Algorithm', linestyle='--')
plt.plot(iterations, aco, label='Ant Colony Optimization', linestyle='-.')
plt.xlabel('Iterations')
plt.ylabel('Tour Length')
plt.title('Convergence Comparison')
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save to file
plt.savefig("convergence_curve.png", dpi=300)
plt.show()

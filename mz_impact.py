import matplotlib.pyplot as plt
import numpy as np

# Sample data (replace with your real data)
Mz_values = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
solution_quality_burma14 = np.array([3000, 2800, 2600, 2550, 2500, 2480, 2475, 2470, 2468, 2465])
solution_quality_eil76 = np.array([600, 580, 560, 550, 540, 535, 530, 528, 527, 525])

plt.figure(figsize=(8, 5))

plt.plot(Mz_values, solution_quality_burma14, marker='o', label='burma14')
plt.plot(Mz_values, solution_quality_eil76, marker='s', label='eil76')

plt.xlabel(r'$M_z$')
plt.ylabel('Solution Quality (Tour Length)')
plt.title('Impact of $M_z$ on Solution Quality')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig('mz_impact.png', dpi=300)
plt.show()

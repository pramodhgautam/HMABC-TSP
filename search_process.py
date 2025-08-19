import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

fig, axs = plt.subplots(1, 2, figsize=(12,5))

# (a) Mutation operators schematic
G = nx.path_graph(6)
pos = nx.spring_layout(G, seed=42)

nx.draw(G, pos, with_labels=True, node_color='lightblue', ax=axs[0], node_size=800)
axs[0].set_title('(a) Mutation Operators')

# Draw arrows to show mutations (random example)
axs[0].arrow(pos[1][0], pos[1][1]+0.05, pos[3][0]-pos[1][0], pos[3][1]-pos[1][1]-0.1,
             head_width=0.05, head_length=0.05, fc='red', ec='red')
axs[0].arrow(pos[4][0], pos[4][1]-0.05, pos[2][0]-pos[4][0], pos[2][1]-pos[4][1]+0.1,
             head_width=0.05, head_length=0.05, fc='green', ec='green')

# (b) Local search integration - path improvement
points = np.array([
    [1, 2], [2, 3], [3, 1.5], [4, 2.5], [5, 2]
])
axs[1].plot(points[:,0], points[:,1], '-o', label='Initial Path', color='blue')

# Improved path (simulate local search improvement)
improved_points = points.copy()
improved_points[[2,3]] = improved_points[[3,2]]  # swap two points

axs[1].plot(improved_points[:,0], improved_points[:,1], '-o', label='Improved Path', color='orange')

for i, txt in enumerate(range(1,6)):
    axs[1].annotate(txt, (points[i,0], points[i,1]+0.1))

axs[1].set_title('(b) Local Search Integration')
axs[1].legend()
axs[1].grid(True)

plt.tight_layout()
plt.savefig('search_process.png', dpi=300)
# plt.show()

import matplotlib.pyplot as plt
import numpy as np

# =========================================================
# NODE SCALABILITY DATA
# =========================================================

nodes = [10, 50, 100, 200, 500]

verification_delay = [0.01, 0.04, 0.09, 0.18, 0.42]

# =========================================================
# VISUALIZATION
# =========================================================

plt.figure(figsize=(8,5))

plt.plot(nodes, verification_delay, marker='o')

plt.xlabel("Number of Nodes")
plt.ylabel("Verification Delay (sec)")

plt.title("Node Scalability Analysis")

for x, y in zip(nodes, verification_delay):
    plt.text(x, y, f"{y:.2f}")

plt.tight_layout()

plt.savefig("results/node_scalability.png")

plt.show()

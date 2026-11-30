# import simpy
import random
import matplotlib.pyplot as plt

# =========================================================
# SETTINGS
# =========================================================

NUM_NODES = [10, 50, 100, 200]

avg_delays = []

# =========================================================
# NETWORK MODEL
# =========================================================

for nodes in NUM_NODES:

    delays = []

    for _ in range(50):

        network_delay = random.uniform(0.05, 0.2)

        propagation = network_delay * (nodes / 10)

        delays.append(propagation)

    avg_delays.append(sum(delays)/len(delays))

# =========================================================
# VISUALIZATION
# =========================================================

plt.figure(figsize=(8,5))

plt.plot(NUM_NODES, avg_delays, marker='o')

plt.xlabel("Number of Nodes")
plt.ylabel("Propagation Delay (sec)")

plt.title("Propagation Delay vs Node Count")

for x, y in zip(NUM_NODES, avg_delays):
    plt.text(x, y, f"{y:.2f}")

plt.tight_layout()

plt.savefig("results/propagation_delay.png")

plt.show()

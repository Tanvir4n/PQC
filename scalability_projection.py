import matplotlib.pyplot as plt

TX_PER_BLOCK = 1000
HYBRID_SIG_SIZE = 2484
CLASSICAL_SIG_SIZE = 64

blocks = list(range(1, 51))

hybrid_storage = []
classical_storage = []

for b in blocks:

    hybrid_size = b * TX_PER_BLOCK * HYBRID_SIG_SIZE
    classical_size = b * TX_PER_BLOCK * CLASSICAL_SIG_SIZE

    hybrid_storage.append(hybrid_size / (1024 * 1024))
    classical_storage.append(classical_size / (1024 * 1024))


plt.figure(figsize=(8,5))

plt.plot(blocks, hybrid_storage, label="Hybrid Blockchain")
plt.plot(blocks, classical_storage, label="Classical Blockchain")

plt.xlabel("Block Count")
plt.ylabel("Storage (MB)")
plt.title("Blockchain Storage Growth")

plt.legend()

plt.savefig("results/storage_growth.png")

#plt.show()
plt.close()

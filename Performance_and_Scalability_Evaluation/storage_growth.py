import matplotlib.pyplot as plt

# =========================================================
# DATA
# =========================================================

transactions = [100, 500, 1000, 5000]

ecdsa_size = [tx * 64 / 1024 for tx in transactions]

hybrid_size = [tx * 2484 / 1024 for tx in transactions]

# =========================================================
# VISUALIZATION
# =========================================================

plt.figure(figsize=(8,5))

plt.plot(transactions, ecdsa_size,
         marker='o',
         label='ECDSA')

plt.plot(transactions, hybrid_size,
         marker='o',
         label='Hybrid')

plt.xlabel("Transactions per Block")
plt.ylabel("Block Size (KB)")

plt.title("Blockchain Storage Growth")

plt.legend()

plt.tight_layout()

plt.savefig("results/storage_growth.png")

plt.show()

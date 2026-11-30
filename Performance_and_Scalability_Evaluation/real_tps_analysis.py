import time
import matplotlib.pyplot as plt
import oqs
from ecdsa import SigningKey, SECP256k1

# =========================================================
# SETTINGS
# =========================================================

transaction_counts = [100, 500, 1000, 5000]

tps_results = []

message = b"Quantum Blockchain Transaction"

# =========================================================
# ECDSA SETUP
# =========================================================

sk_e = SigningKey.generate(curve=SECP256k1)

# =========================================================
# DILITHIUM SETUP
# =========================================================

sig = oqs.Signature("Dilithium2")

public_key = sig.generate_keypair()

# =========================================================
# REAL TPS BENCHMARK
# =========================================================

for tx_count in transaction_counts:

    start = time.time()

    for _ in range(tx_count):

        # ECDSA Signature
        sig_e = sk_e.sign(message)

        # Dilithium Signature
        sig_pq = sig.sign(message)

    end = time.time()

    total_time = end - start

    tps = tx_count / total_time

    tps_results.append(tps)

    print(f"Transactions: {tx_count}")
    print(f"Execution Time: {total_time:.4f} sec")
    print(f"TPS: {tps:.2f}\n")

# =========================================================
# VISUALIZATION
# =========================================================

plt.figure(figsize=(8,5))

plt.plot(transaction_counts, tps_results, marker='o')

plt.xlabel("Transaction Count")
plt.ylabel("Transactions Per Second")

plt.title("Hybrid Blockchain TPS Analysis")

for x, y in zip(transaction_counts, tps_results):
    plt.text(x, y, f"{y:.2f}")

plt.tight_layout()

plt.savefig("results/real_tps_analysis.png")

plt.show()

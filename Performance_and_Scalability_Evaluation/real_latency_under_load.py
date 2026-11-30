import time
import matplotlib.pyplot as plt
import oqs
from ecdsa import SigningKey, SECP256k1

# =========================================================
# SETTINGS
# =========================================================

transaction_counts = [100, 500, 1000, 5000]

latencies = []

message = b"Hybrid Blockchain Transaction"

# =========================================================
# ECDSA SETUP
# =========================================================

sk_e = SigningKey.generate(curve=SECP256k1)
vk_e = sk_e.verifying_key

# =========================================================
# DILITHIUM SETUP
# =========================================================

sig = oqs.Signature("Dilithium2")

public_key = sig.generate_keypair()

# =========================================================
# REAL LATENCY TEST
# =========================================================

for tx_count in transaction_counts:

    verification_times = []

    for _ in range(tx_count):

        # Generate signatures
        sig_e = sk_e.sign(message)
        sig_pq = sig.sign(message)

        # Measure verification
        start = time.time()

        e_valid = vk_e.verify(sig_e, message)
        pq_valid = sig.verify(message, sig_pq, public_key)

        end = time.time()

        verification_times.append(end - start)

    avg_latency = sum(verification_times) / len(verification_times)

    latencies.append(avg_latency)

    print(f"Transactions: {tx_count}")
    print(f"Average Verification Latency: {avg_latency:.6f} sec\n")

# =========================================================
# VISUALIZATION
# =========================================================

plt.figure(figsize=(8,5))

plt.plot(transaction_counts, latencies, marker='o')

plt.xlabel("Number of Transactions")
plt.ylabel("Verification Latency (sec)")

plt.title("Latency Under Load")

for x, y in zip(transaction_counts, latencies):
    plt.text(x, y, f"{y:.6f}")

plt.tight_layout()

plt.savefig("results/real_latency_under_load.png")

plt.show()

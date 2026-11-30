import time
import os
import matplotlib.pyplot as plt
import oqs
from ecdsa import SigningKey, SECP256k1

# =========================================================
# SETTINGS
# =========================================================

TOTAL_TRANSACTIONS = 1000
message = b"Hybrid Blockchain Transaction"

# =========================================================
# CREATE RESULTS DIRECTORY
# =========================================================

os.makedirs("results", exist_ok=True)

# =========================================================
# ECDSA SETUP
# =========================================================

sk_e = SigningKey.generate(curve=SECP256k1)

# =========================================================
# DILITHIUM SETUP
# =========================================================

sig_pq = oqs.Signature("Dilithium2")
public_key = sig_pq.generate_keypair()

# =========================================================
# TPS BENCHMARK
# =========================================================

start = time.time()

for _ in range(TOTAL_TRANSACTIONS):

    # ECDSA Signature
    sig_e = sk_e.sign(message)

    # Dilithium Signature
    signature_pq = sig_pq.sign(message)

end = time.time()

execution_time = end - start

TPS = TOTAL_TRANSACTIONS / execution_time

print(f"\nTotal Transactions: {TOTAL_TRANSACTIONS}")
print(f"Execution Time: {execution_time:.4f} sec")
print(f"TPS: {TPS:.2f}")

# =========================================================
# VISUALIZATION
# =========================================================

plt.figure(figsize=(6, 5))

plt.bar(["Hybrid TPS"], [TPS])

plt.ylabel("Transactions Per Second")
plt.title("Hybrid Blockchain Throughput")

plt.text(
    0,
    TPS,
    f"{TPS:.2f}",
    ha='center',
    va='bottom',
    fontsize=10
)

plt.tight_layout()

# Save figure
plt.savefig("results/tps_analysis.png", dpi=300)

# Show plot
plt.show()

print("\nTPS graph saved successfully!")

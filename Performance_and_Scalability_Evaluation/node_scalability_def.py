import time
import os
import matplotlib.pyplot as plt
import oqs
from ecdsa import SigningKey, SECP256k1

# =========================================================
# CREATE RESULTS DIRECTORY
# =========================================================

os.makedirs("results", exist_ok=True)

# =========================================================
# NODE SETTINGS
# =========================================================

nodes = [10, 50, 100, 200, 500]

verification_delay = []

message = b"Hybrid Blockchain Transaction"

# =========================================================
# KEY GENERATION
# =========================================================

# ECDSA
sk_e = SigningKey.generate(curve=SECP256k1)
vk_e = sk_e.verifying_key

# Dilithium
sig_pq = oqs.Signature("Dilithium2")
public_key_pq = sig_pq.generate_keypair()

# =========================================================
# SCALABILITY TEST
# =========================================================

for n in nodes:

    start = time.time()

    for _ in range(n):

        # ECDSA sign
        sig_e = sk_e.sign(message)

        # Dilithium sign
        sig_d = sig_pq.sign(message)

        # ECDSA verify
        vk_e.verify(sig_e, message)

        # Dilithium verify
        sig_pq.verify(message, sig_d, public_key_pq)

    end = time.time()

    avg_delay = (end - start) / n

    verification_delay.append(avg_delay)

    print(f"Nodes: {n} | Avg Verification Delay: {avg_delay:.6f} sec")

# =========================================================
# VISUALIZATION
# =========================================================

plt.figure(figsize=(8,5))

plt.plot(nodes, verification_delay, marker='o')

plt.xlabel("Number of Nodes")
plt.ylabel("Average Verification Delay (sec)")

plt.title("Hybrid Blockchain Node Scalability Analysis")

for x, y in zip(nodes, verification_delay):
    plt.text(x, y, f"{y:.4f}")

plt.tight_layout()

plt.savefig("results/node_scalability.png", dpi=300)

plt.show()

print("\nNode scalability graph saved successfully!")

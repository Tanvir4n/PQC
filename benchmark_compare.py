import time
import oqs
import hashlib
from ecdsa import SigningKey, SECP256k1

# =========================================================
# SETTINGS
# =========================================================

ITERATIONS = 100
message = b"Quantum-Resilient Blockchain Transaction"

# =========================================================
# ECDSA BENCHMARK
# =========================================================

ecdsa_sign_times = []
ecdsa_verify_times = []

sk_e = SigningKey.generate(curve=SECP256k1)
vk_e = sk_e.verifying_key

for _ in range(ITERATIONS):

    # Sign
    start = time.time()
    sig_e = sk_e.sign(message)
    ecdsa_sign_times.append(time.time() - start)

    # Verify
    start = time.time()
    vk_e.verify(sig_e, message)
    ecdsa_verify_times.append(time.time() - start)

ecdsa_sig_size = len(sig_e)

# =========================================================
# DILITHIUM BENCHMARK
# =========================================================

pq_sign_times = []
pq_verify_times = []

sig = oqs.Signature("Dilithium2")

public_key = sig.generate_keypair()
secret_key = sig.export_secret_key()

for _ in range(ITERATIONS):

    # Sign
    start = time.time()
    signature_pq = sig.sign(message)
    pq_sign_times.append(time.time() - start)

    # Verify
    start = time.time()
    sig.verify(message, signature_pq, public_key)
    pq_verify_times.append(time.time() - start)

pq_sig_size = len(signature_pq)

# =========================================================
# HYBRID BENCHMARK
# =========================================================

hybrid_sign_times = []
hybrid_verify_times = []

for _ in range(ITERATIONS):

    # Hybrid Sign
    start = time.time()

    sig_e = sk_e.sign(message)
    signature_pq = sig.sign(message)

    hybrid_sign_times.append(time.time() - start)

    # Hybrid Verify
    start = time.time()

    e_valid = vk_e.verify(sig_e, message)
    pq_valid = sig.verify(message, signature_pq, public_key)

    hybrid_verify_times.append(time.time() - start)

hybrid_sig_size = len(sig_e) + len(signature_pq)

# =========================================================
# PRINT RESULTS
# =========================================================

print("\n================ COMPARATIVE RESULTS ================\n")

print(f"{'Scheme':<15} {'Sign Time':<15} {'Verify Time':<15} {'Sig Size'}")

print("-" * 60)

print(f"{'ECDSA':<15} "
      f"{sum(ecdsa_sign_times)/ITERATIONS:.6f} s   "
      f"{sum(ecdsa_verify_times)/ITERATIONS:.6f} s   "
      f"{ecdsa_sig_size} bytes")

print(f"{'Dilithium2':<15} "
      f"{sum(pq_sign_times)/ITERATIONS:.6f} s   "
      f"{sum(pq_verify_times)/ITERATIONS:.6f} s   "
      f"{pq_sig_size} bytes")

print(f"{'Hybrid':<15} "
      f"{sum(hybrid_sign_times)/ITERATIONS:.6f} s   "
      f"{sum(hybrid_verify_times)/ITERATIONS:.6f} s   "
      f"{hybrid_sig_size} bytes")

from crypto.hybrid_module import HybridModule

msg = b"Quantum Secure Blockchain"

hybrid = HybridModule()

signature = hybrid.sign(msg)

print("=" * 50)

print("Hybrid Signature Created")

print()

print("Verification :", hybrid.verify(msg, signature))

print()

print("Public Key :", hybrid.public_key_size())

print("Private Key :", hybrid.private_key_size())

print("Signature :", hybrid.signature_size(signature))

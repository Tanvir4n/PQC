from hybrid_crypto import HybridUser

# Example transaction message
message = b"Tanvir sends 10 coins to Hasan"

# Create user
user = HybridUser()

print("Hybrid Address:")
print(user.address)

# Sign transaction
signature = user.sign_transaction(message)

print("\nSignature Sizes:")
print("ECDSA:", len(signature["sig_classical"]), "bytes")
print("PQC:", len(signature["sig_pqc"]), "bytes")

# Verify transaction
valid = user.verify_transaction(message, signature)

print("\nTransaction verification result:")
print(valid)

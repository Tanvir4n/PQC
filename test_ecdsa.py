from crypto.ecdsa_module import ECDSAModule

ecdsa = ECDSAModule()

ecdsa.generate_keys()

message = b"Hybrid Blockchain"

signature = ecdsa.sign(message)

print("Verification :", ecdsa.verify(message, signature))

print("Public Key Size :", ecdsa.public_key_size())

print("Private Key Size :", ecdsa.private_key_size())

print("Signature Size :", ecdsa.signature_size(signature))

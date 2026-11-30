from crypto.dilithium_module import DilithiumModule

msg = b"Hello Quantum World"

d = DilithiumModule()

pk, sk = d.generate_keys()

sig = d.sign(msg)

ok = d.verify(msg, sig)

print("=" * 40)

print("Verification :", ok)

print("Public Key Size :", d.public_key_size())

print("Private Key Size :", d.private_key_size())

print("Signature Size :", d.signature_size(sig))

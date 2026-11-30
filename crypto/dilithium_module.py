"""
crypto/dilithium_module.py
----------------------------------------------------
CRYSTALS-Dilithium (ML-DSA-65)

Open Quantum Safe
"""

import oqs


class DilithiumModule:

    def __init__(self, alg_name="ML-DSA-65"):

        self.alg_name = alg_name

        self.signer = oqs.Signature(self.alg_name)

        self.public_key = None
        self.private_key = None

    def generate_keys(self):

        self.public_key = self.signer.generate_keypair()

        self.private_key = self.signer.export_secret_key()

        return self.public_key, self.private_key

    def sign(self, message: bytes):

        return self.signer.sign(message)

    def verify(self, message: bytes, signature: bytes):

        verifier = oqs.Signature(self.alg_name)

        return verifier.verify(
            message,
            signature,
            self.public_key
        )

    def public_key_size(self):

        return len(self.public_key)

    def private_key_size(self):

        return len(self.private_key)

    def signature_size(self, signature):

        return len(signature)

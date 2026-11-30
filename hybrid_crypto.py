import hashlib
import oqs
from ecdsa import SigningKey, SECP256k1


class HybridUser:

    def __init__(self):

        # ----- Classical ECDSA Keypair -----
        self.ecdsa_private = SigningKey.generate(curve=SECP256k1)
        self.ecdsa_public = self.ecdsa_private.get_verifying_key()

        # ----- Post-Quantum Keypair (ML-DSA-44) -----
        self.pq = oqs.Signature("ML-DSA-44")
        self.pq_public = self.pq.generate_keypair()

        # ----- Hybrid Address -----
        self.address = self.generate_address()

    def generate_address(self):

        combined = self.ecdsa_public.to_string() + self.pq_public
        address = hashlib.sha256(combined).hexdigest()

        return address

    def sign_transaction(self, message: bytes):

        sig_classical = self.ecdsa_private.sign(message)

        sig_pqc = self.pq.sign(message)

        signature = {
            "sig_classical": sig_classical,
            "sig_pqc": sig_pqc
        }

        return signature

    def verify_transaction(self, message: bytes, signature):

        # Verify classical signature
        try:
            classical_valid = self.ecdsa_public.verify(
                signature["sig_classical"],
                message
            )
        except:
            classical_valid = False

        # Verify PQ signature
        pq_valid = self.pq.verify(
            message,
            signature["sig_pqc"],
            self.pq_public
        )

        return classical_valid and pq_valid

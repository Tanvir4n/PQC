"""
ECDSA Module
-------------
Implements:
    - Key Generation
    - Signing
    - Verification
    - Key Size Measurement
    - Signature Size Measurement

Curve:
    SECP256K1 (used in Bitcoin)

Author:
    HybridPQBlockchain Project
"""

from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.serialization import (
    Encoding,
    PrivateFormat,
    PublicFormat,
    NoEncryption,
)
from cryptography.exceptions import InvalidSignature


class ECDSAModule:
    def __init__(self):
        self.private_key = None
        self.public_key = None

    # -----------------------------------------------------
    # Generate Key Pair
    # -----------------------------------------------------
    def generate_keys(self):

        self.private_key = ec.generate_private_key(ec.SECP256K1())

        self.public_key = self.private_key.public_key()

        return self.private_key, self.public_key

    # -----------------------------------------------------
    # Sign Message
    # -----------------------------------------------------
    def sign(self, message: bytes):

        signature = self.private_key.sign(
            message,
            ec.ECDSA(hashes.SHA256())
        )

        return signature

    # -----------------------------------------------------
    # Verify Signature
    # -----------------------------------------------------
    def verify(self, message: bytes, signature: bytes):

        try:

            self.public_key.verify(
                signature,
                message,
                ec.ECDSA(hashes.SHA256())
            )

            return True

        except InvalidSignature:

            return False

    # -----------------------------------------------------
    # Export Public Key Bytes
    # -----------------------------------------------------
    def public_key_bytes(self):

        return self.public_key.public_bytes(
            encoding=Encoding.X962,
            format=PublicFormat.UncompressedPoint
        )

    # -----------------------------------------------------
    # Export Private Key Bytes
    # -----------------------------------------------------
    def private_key_bytes(self):

        return self.private_key.private_bytes(
            encoding=Encoding.DER,
            format=PrivateFormat.PKCS8,
            encryption_algorithm=NoEncryption()
        )

    # -----------------------------------------------------
    # Public Key Size
    # -----------------------------------------------------
    def public_key_size(self):

        return len(self.public_key_bytes())

    # -----------------------------------------------------
    # Private Key Size
    # -----------------------------------------------------
    def private_key_size(self):

        return len(self.private_key_bytes())

    # -----------------------------------------------------
    # Signature Size
    # -----------------------------------------------------
    @staticmethod
    def signature_size(signature):

        return len(signature)

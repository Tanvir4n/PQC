"""
===========================================================
Proposed Hybrid Digital Signature Framework
ECDSA + ML-DSA-65 (CRYSTALS-Dilithium)

Author:
Md. Tanvir Hasan

Description:
    Hybrid digital signature framework combining
    classical ECDSA with post-quantum ML-DSA-65.
===========================================================
"""

import hashlib
import time

from crypto.ecdsa_module import ECDSAModule
from crypto.dilithium_module import DilithiumModule


class HybridModule:

    def __init__(self):

        self.ecdsa = ECDSAModule()
        self.dilithium = DilithiumModule()

        self.generate_keys()

    # --------------------------------------------------
    # Generate Both Key Pairs
    # --------------------------------------------------

    def generate_keys(self):

        self.ecdsa.generate_keys()

        self.dilithium.generate_keys()

        return True

    # --------------------------------------------------
    # SHA3-512 Canonical Digest
    # --------------------------------------------------

    def canonical_hash(self, message: bytes):

        return hashlib.sha3_512(message).digest()

    # --------------------------------------------------
    # Hybrid Signing
    # --------------------------------------------------

    def sign(self, message: bytes):

        digest = self.canonical_hash(message)

        ecdsa_signature = self.ecdsa.sign(digest)

        dilithium_signature = self.dilithium.sign(digest)

        hybrid_signature = {

            "version": 1,

            "algorithm": "ECDSA+MLDSA65",

            "timestamp": int(time.time()),

            "digest": digest,

            "ecdsa_signature": ecdsa_signature,

            "dilithium_signature": dilithium_signature

        }

        return hybrid_signature

    # --------------------------------------------------
    # Hybrid Verification
    # --------------------------------------------------

    def verify(self, message: bytes, signature):

        digest = self.canonical_hash(message)

        if digest != signature["digest"]:
            return False

        ecdsa_valid = self.ecdsa.verify(

            digest,

            signature["ecdsa_signature"]

        )

        dilithium_valid = self.dilithium.verify(

            digest,

            signature["dilithium_signature"]

        )

        return ecdsa_valid and dilithium_valid

    # --------------------------------------------------
    # Signature Size
    # --------------------------------------------------

    def signature_size(self, signature):

        return (

            len(signature["ecdsa_signature"])

            +

            len(signature["dilithium_signature"])

        )

    # --------------------------------------------------
    # Public Key Size
    # --------------------------------------------------

    def public_key_size(self):

        return (

            self.ecdsa.public_key_size()

            +

            self.dilithium.public_key_size()

        )

    # --------------------------------------------------
    # Private Key Size
    # --------------------------------------------------

    def private_key_size(self):

        return (

            self.ecdsa.private_key_size()

            +

            self.dilithium.private_key_size()

        )

    # --------------------------------------------------
    # Hybrid Information
    # --------------------------------------------------

    def info(self):

        return {

            "Framework": "Hybrid PQC",

            "Classical Algorithm": "ECDSA (SECP256K1)",

            "Post Quantum Algorithm": "ML-DSA-65",

            "Hash Function": "SHA3-512"

        }
